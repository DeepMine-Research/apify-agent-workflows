"""List workflow kits or print the catalog entry for a selected vertical."""

import argparse
import json
from pathlib import Path


def main():
    path = Path(__file__).resolve().parents[1] / "catalog" / "verticals.json"
    verticals = json.loads(path.read_text(encoding="utf-8"))["verticals"]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vertical", nargs="?", choices=[item["id"] for item in verticals],
                        help="omit to list all verticals")
    args = parser.parse_args()
    if args.vertical is None:
        for item in verticals:
            print(f"{item['id']}\t{item['name']}\t{item['repo_url']}")
    else:
        item = next(item for item in verticals if item["id"] == args.vertical)
        print(json.dumps(item, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
