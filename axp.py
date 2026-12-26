"""List and run the experiments shipped with this repository."""

import argparse
from pathlib import Path
import subprocess
import sys


def main():
    root = Path(__file__).resolve().parent / "experiments"
    scripts = {p.parent.name: p for p in sorted(root.glob("*/run.py"))}
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("list", help="list available experiments")
    run = commands.add_parser("run", help="run an experiment")
    run.add_argument("experiment", choices=scripts)
    args = parser.parse_args()
    if args.command == "list":
        for name in scripts:
            print(name)
        return 0
    script = scripts[args.experiment]
    return subprocess.call([sys.executable, str(script)], cwd=script.parent)


if __name__ == "__main__":
    sys.exit(main())
