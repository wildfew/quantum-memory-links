"""Run the ten finite checks, stopping at the first failure."""

import shutil
import subprocess
import sys
from pathlib import Path


CODE = Path(__file__).resolve().parent / "code"
CHECKS = (
    "check_report_cut.py",
    "check_delay_and_lottery.py",
    "check_adaptive_switching.py",
    "check_private_switching.py",
    "check-private-memory.cjs",
    "check_secret_routing.py",
    "check_routes.cjs",
    "check_lsv.py",
    "verify_geometry.py",
    "verify_routing.mjs",
)


def main():
    if sys.version_info < (3, 10):
        sys.exit("Python 3.10 or later is required.")
    node = shutil.which("node")
    if not node:
        sys.exit("Node.js 18 or later is required. Add node to PATH.")
    version = subprocess.check_output([node, "--version"], text=True).strip()
    if int(version.lstrip("v").split(".")[0]) < 18:
        sys.exit(f"Node.js 18 or later is required. Found {version}.")
    print(f"Python {sys.version.split()[0]} | Node.js {version}")

    for index, name in enumerate(CHECKS, 1):
        print(f"\n[{index}/{len(CHECKS)}] {name}", flush=True)
        command = [sys.executable, "-I", "-B"] if name.endswith(".py") else [node]
        result = subprocess.run([*command, name], cwd=CODE)
        if result.returncode:
            sys.exit(f"{name} failed with exit code {result.returncode}.")
    print(f"\nAll {len(CHECKS)} checks passed.")


if __name__ == "__main__":
    main()
