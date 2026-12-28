#!/usr/bin/env python3
"""Offline IPv4 overlap exercise. No network calls, privilege changes or file writes."""
import argparse
import ipaddress
import itertools
import json
import sys
from pathlib import Path


def cidr(value):
    if not isinstance(value, str) or "/" not in value:
        raise ValueError(f"expected a network with a prefix length, got {value!r}")
    return ipaddress.IPv4Network(value, strict=True)


def saved_routes(path):
    """Read local JSON from ip -j -4 route show table all, ignoring only catch-all routes."""
    rows = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(rows, list) or not rows:
        raise ValueError("expected a nonempty JSON array of IPv4 routes")
    count = 0
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("dst"), str):
            raise ValueError("expected a route with a string dst")
        dst = row["dst"]
        if dst in ("default", "0.0.0.0/0"):
            continue
        network = ipaddress.IPv4Network(dst, strict=True)
        count += 1
        yield "saved route", network
    if count == 0:
        raise ValueError("route input has no specific IPv4 destinations to compare")


def assess(args):
    lan, pods, services = map(cidr, (args.lan, args.pods, args.services))
    networks = [("node LAN", lan), ("Pods", pods), ("Services", services)]
    nodes = [ipaddress.IPv4Address(n) for n in
             (args.node or ["172.22.40.10", "172.22.40.11", "172.22.40.12"])]
    other = [("reserved", cidr(value)) for value in args.avoid]
    for path in args.routes_json:
        other.extend(saved_routes(path))
    issues = []
    if lan.prefixlen > 30:
        issues.append("this exercise expects a multi-host LAN with a conventional broadcast address")
    if len(nodes) != len(set(nodes)):
        issues.append("duplicate node address")
    for node in nodes:
        if node not in lan or node in (lan.network_address, lan.broadcast_address):
            issues.append(f"{node} is outside usable host addresses for {lan}")
    for (name, net), (peer, region) in itertools.combinations(networks, 2):
        if net.overlaps(region):
            issues.append(f"{name} {net} overlaps {peer} {region}")
    for name, net in networks[1:]:
        for source, region in other:
            if net.overlaps(region):
                issues.append(f"{name} {net} overlaps {source} {region}")
    print(f"IPv4 lab plan | LAN {lan} | Pods {pods} | Services {services}")
    print(f"Compared {len(nodes)} node entries and {len(other)} extra prefixes.")
    if issues:
        for issue in sorted(set(issues)):
            print("REVIEW |", issue)
        return 1
    print("PASS | No conflict among the supplied prefixes and node addresses.")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lan", default="172.22.40.0/24")
    parser.add_argument("--pods", default="10.244.0.0/16")
    parser.add_argument("--services", default="10.96.0.0/12")
    parser.add_argument("--node", action="append", help="repeat for every node, replaces all defaults")
    parser.add_argument("--avoid", action="append", default=[], help="additional prefix to exclude from Pod and Service space")
    parser.add_argument("--routes-json", action="append", default=[], help="saved output from ip -j -4 route show table all")
    args = parser.parse_args()
    try:
        return assess(args)
    except (ValueError, OSError, TypeError) as exc:
        print("INPUT ERROR |", exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
