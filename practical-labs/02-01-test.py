#!/usr/bin/env python3
"""Run the planner as a learner would, against fictional local inputs."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile


def check(code, expected, *arguments):
    script = Path(__file__).with_name("02-01-plan.py")
    result = subprocess.run([sys.executable, str(script), *arguments],
                            text=True, capture_output=True, check=False)
    output = result.stdout + result.stderr
    if result.returncode != code or expected not in output:
        raise AssertionError((arguments, result.returncode, output))
    print("OK", code, expected)


check(0, "PASS")
check(1, "overlaps Services", "--pods", "10.100.0.0/16")
check(1, "LAN 172.22.40.0/24 overlaps Pods", "--pods", "172.22.0.0/16")
check(1, "duplicate node", "--node", "172.22.40.10", "--node", "172.22.40.10")
check(1, "outside usable", "--node", "172.22.40.255")
check(1, "outside usable", "--node", "172.22.41.10")
check(1, "overlaps reserved", "--avoid", "10.0.0.0/8")
check(0, "PASS", "--avoid", "10.112.0.0/16")
check(2, "INPUT ERROR", "--pods", "10.244.1.1/16")
check(2, "INPUT ERROR", "--services", "fd00::/108")
with tempfile.TemporaryDirectory() as directory:
    route_file = Path(directory) / "routes.json"
    for rows, code, expected in [
        ([{"dst": "default"}, {"dst": "172.22.40.0/24"}], 0, "PASS"),
        ([{"dst": "0.0.0.0/0"}, {"dst": "10.244.8.1"}], 1, "saved route 10.244.8.1/32"),
        ([{"dst": "10.0.0.0/8"}], 1, "Services 10.96.0.0/12 overlaps"),
        ([{"dst": "default"}], 2, "INPUT ERROR"),
        ([{"bad": 1}], 2, "INPUT ERROR"),
        ([], 2, "INPUT ERROR"),
    ]:
        route_file.write_text(json.dumps(rows), encoding="utf-8")
        check(code, expected, "--routes-json", str(route_file))
print("All 16 planner cases passed.")
