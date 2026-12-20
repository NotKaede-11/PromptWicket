"""Select a standalone prompt by ID. This command prints text only."""
import argparse
import sys

from validate import ROOT, catalog, extract


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("id", nargs="?", help="omit to list the catalog")
    args = parser.parse_args()
    rows = catalog()
    if args.id is None:
        for row in rows:
            print(f"{row['id']:<18} {row['category']} / {row['title']}")
        return
    for row in rows:
        if row["id"] == args.id:
            print(extract(ROOT, row))
            return
    parser.error("unknown ID, omit the argument to list prompts")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
