"""Read the public DC-S5 index or check the identity of a local file."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "atlas.json"


def load():
    return json.loads(DATA.read_text(encoding="utf-8"))


def validate(data):
    chapters = data["chapters"]
    if [row["id"] for row in chapters] != [f"F{i}" for i in range(24, 38)]:
        raise ValueError("Chapter order or membership changed")
    if not re.fullmatch("[0-9a-f]{64}", data["container_sha256"]):
        raise ValueError("Expected a complete container checksum")
    counts = data["inventory"]
    if any(type(n) is not int or n < 0 for n in counts.values()):
        raise ValueError("Invalid inventory count")
    if counts["components"] + counts["paths"] != sum(
        counts[k] for k in ("demonstrated", "structural", "inferred", "open")
    ):
        raise ValueError("Inventory totals disagree")
    for row in chapters:
        for field in ("title", "question", "observation", "control", "open"):
            if not row[field].strip():
                raise ValueError(f"{row['id']} needs {field}")
        if row["method"] not in {"Replay", "Archive", "Static"}:
            raise ValueError("Unknown observation method")
        refs = row["evidence"]
        if not refs or len(refs) != len(set(refs)) or any(
            not re.fullmatch("E[0-9]{4}", ref) for ref in refs
        ):
            raise ValueError("Empty, duplicate or malformed reference")


def search(data, term):
    for row in data["chapters"]:
        text = " ".join(str(value) for value in row.values())
        if term.casefold() in text.casefold():
            yield row


def render(data):
    lines = ["# DC-S5 V2.9 research atlas", "",
             "Generated from [the public index](../data/atlas.json). "
             "See [methods and limits](METHODS.md) for what each label means.", ""]
    for row in data["chapters"]:
        lines.append(f"- [{row['id']} · {row['title']}](#{row['id'].lower()})")
    for row in data["chapters"]:
        lines.extend(["", f"## {row['id']}", "",
                      f"**{row['title']}** · {row['method']} · " + " / ".join(row["evidence"]),
                      "", "### " + row["question"], "", row["observation"], "",
                      "**Control.** " + row["control"], "",
                      "**Open question.** " + row["open"]])
    return "\n".join(lines) + "\n"


def fingerprint(path, expected):
    if not path.is_file():
        raise ValueError("Supply one local, regular file")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest() == expected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("query").add_argument("term")
    sub.add_parser("check")
    sub.add_parser("render")
    sub.add_parser("identify").add_argument("file", type=Path)
    args = parser.parse_args()
    data = load()
    validate(data)
    if args.command == "identify":
        try:
            match = fingerprint(args.file, data["container_sha256"])
        except (ValueError, OSError):
            print("Cannot read a regular local file.", file=sys.stderr)
            return 2
        print("Matches the DC-S5 V2.9 reference." if match else
              "No match to this reference. Check the model, revision and file type.")
        return 0 if match else 1
    if args.command == "query":
        rows = list(search(data, args.term))
        for row in rows:
            print(row["id"], row["title"], "·", row["method"], *row["evidence"])
            print(row["observation"])
            print("Control —", row["control"])
            print("Open —", row["open"], "\n")
        return 0 if rows else 1
    if args.command == "render":
        sys.stdout.write(render(data))
        return 0
    if render(data) != (ROOT / "docs" / "ATLAS.md").read_text(encoding="utf-8"):
        print("Regenerate docs/ATLAS.md", file=sys.stderr)
        return 1
    print("14 chapters checked. Inventory balanced. Generated atlas matches the index.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
