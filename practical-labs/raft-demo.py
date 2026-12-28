#!/usr/bin/env python3
"""Run a three-voter etcd experiment in a temporary directory on a private Linux host.

This program never targets Kubernetes, reads kubeconfig or accepts a cluster URL.
Only the child processes started by this invocation can be stopped.
"""
import argparse
import json
import os
from pathlib import Path
import secrets
import socket
import subprocess
import tempfile
import time


def free_urls():
    sockets = []
    try:
        for _ in range(6):
            s = socket.socket()
            s.bind(("127.0.0.1", 0))
            sockets.append(s)
        return ["http://127.0.0.1:%d" % s.getsockname()[1] for s in sockets]
    finally:
        for s in sockets:
            s.close()


def run(folder, tmp):
    # No inherited etcd, etcdctl, proxy or Kubernetes configuration.
    env = {"PATH": os.defpath, "HOME": str(tmp)}
    urls = free_urls()
    clients, peers = urls[:3], urls[3:]
    token = "lesson-" + secrets.token_hex(12)
    members = ",".join(f"m{i}={url}" for i, url in enumerate(peers))
    children = {}
    key = "/training/" + token + "/replicas"

    def launch(i):
        command = [
            folder / "etcd", "--name", f"m{i}", "--data-dir", tmp / f"data{i}",
            "--listen-client-urls", clients[i], "--advertise-client-urls", clients[i],
            "--listen-peer-urls", peers[i], "--initial-advertise-peer-urls", peers[i],
            "--initial-cluster", members, "--initial-cluster-token", token,
            "--initial-cluster-state", "new", "--log-level", "warn",
        ]
        with (tmp / f"m{i}.log").open("ab") as stream:
            children[i] = subprocess.Popen(command, cwd=tmp, env=env,
                                           stdout=stream, stderr=stream)

    def fail(i):
        child = children.pop(i)
        child.kill()
        child.wait(timeout=10)
        print(f"Stopped demo child m{i}", flush=True)

    def ctl(i, *args):
        return subprocess.run([folder / "etcdctl", "--endpoints=" + clients[i],
                               "--dial-timeout=1s", "--command-timeout=2s", *args],
                              cwd=tmp, env=env, timeout=8, text=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    def command(i, *args):
        result = ctl(i, *args)
        if result.returncode:
            raise RuntimeError(result.stderr[-450:])
        return result.stdout.strip()

    def election():
        deadline = time.monotonic() + 35
        while time.monotonic() < deadline:
            states = {}
            for i, child in children.items():
                if child.poll() is not None:
                    raise RuntimeError((tmp / f"m{i}.log").read_text()[-700:])
                result = ctl(i, "endpoint", "status", "-w", "json")
                if result.returncode == 0:
                    states[i] = json.loads(result.stdout)[0]["Status"]
            if len(states) == len(children):
                leaders = {s.get("leader", 0) for s in states.values()}
                terms = {s.get("raftTerm", 0) for s in states.values()}
                if len(leaders) == len(terms) == 1 and 0 not in leaders:
                    for i, status in states.items():
                        if status["header"]["member_id"] in leaders:
                            print(f"Agreement among {len(states)} live voters: "
                                  f"leader=m{i}, term={status['raftTerm']}", flush=True)
                            return i, status["raftTerm"]
            time.sleep(0.3)
        raise RuntimeError("No agreement on leader within 35 seconds")

    def verify(i, expected):
        value = command(i, "get", key, "--print-value-only")
        if value != expected:
            raise RuntimeError("Unexpected value after failover")
        print(f"Linearizable read from m{i}: replicas={value}", flush=True)

    try:
        for i in range(3):
            launch(i)
        first, term = election()
        command(first, "put", key, "1")
        verify((first + 1) % 3, "1")
        fail(first)
        second, new_term = election()
        if second == first or new_term <= term:
            raise RuntimeError("Expected a different leader and a later term")
        verify(second, "1")
        command(second, "put", key, "3")
        other = next(i for i in children if i != second)
        verify(other, "3")
        fail(other)
        # Use a different key. A timeout cannot prove the outcome of a proposal.
        time.sleep(3)
        attempt = ctl(second, "put", key + "-timeout-probe", "9")
        if attempt.returncode == 0 or not any(word in attempt.stderr.lower() for word in
                                              ("deadline", "timeout", "no leader", "timed out")):
            raise RuntimeError("Expected an unavailable write with one of three voters")
        if children[second].poll() is not None:
            raise RuntimeError("The sole survivor also exited")
        print("One of three voters: no successful write acknowledgement", flush=True)
        launch(other)  # Restart the same member with its same private data directory.
        leader, _ = election()
        verify(leader, "3")
        command(leader, "put", key, "4")
        verify(leader, "4")
        print("PASS: leader failover, quorum loss, recovery and confirmed data", flush=True)
    finally:
        for child in children.values():
            if child.poll() is None:
                child.kill()
            child.wait(timeout=10)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bin-dir", type=Path, required=True,
                        help="Directory containing trusted etcd and etcdctl binaries")
    folder = parser.parse_args().bin_dir.resolve()
    for name in ("etcd", "etcdctl"):
        if not (folder / name).is_file() or not os.access(folder / name, os.X_OK):
            parser.error(f"Missing executable {name}")
    with tempfile.TemporaryDirectory(prefix="cka-raft-") as name:
        run(folder, Path(name))
    print("Removed temporary member data and stopped all demo processes")
