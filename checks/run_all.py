"""Run all finite checks with isolated Python interpreters."""

from pathlib import Path
from subprocess import run
from sys import executable, version_info

HERE = Path(__file__).resolve().parent
TESTS = (
    "check_prime.py", "check_lsv.py", "check_catalog.py",
    "check_support.py", "check_report_cut.py", "check_delay_and_lottery.py",
    "check_shells.py",
)


def main():
    if version_info < (3, 10):
        raise SystemExit("Python 3.10 or later is required.")
    for name in TESTS:
        print(f"\n{name}", flush=True)
        run([executable, "-I", "-B", str(HERE / name)], check=True)
    print(f"\nAll {len(TESTS)} checks passed.")


if __name__ == "__main__":
    main()
