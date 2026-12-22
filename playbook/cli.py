import argparse, pathlib
from .generator import generate_plan

def main(argv=None):
    parser = argparse.ArgumentParser(prog="playbook")
    sub = parser.add_subparsers(dest="cmd", required=True)
    new = sub.add_parser("new", help="Generate a project plan markdown")
    new.add_argument("--name", required=True)
    new.add_argument("--team", type=int, default=4)
    new.add_argument("--weeks", type=int, default=8)
    new.add_argument("--out", default="plan.md")
    args = parser.parse_args(argv)
    plan = generate_plan(args.name, team=args.team, weeks=args.weeks)
    pathlib.Path(args.out).write_text(plan)
    print(f"Wrote {args.out} ({len(plan.splitlines())} lines)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
