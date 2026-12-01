#!/usr/bin/env python3
"""One-Liner Room gate script: verify entry.txt and export it for judging."""
import json
import os
import sys

LIMIT = 200


def load_entry():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(path, "rb") as handle:
        return handle.read().decode("utf-8")


def flatten(raw):
    for candidate in raw.replace("\r", "").split("\n"):
        if candidate.strip():
            return candidate.strip()
    return ""


def export(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main():
    receipt = {"ok": False}
    try:
        text = flatten(load_entry())
        if not text:
            receipt["error"] = "blank entry"
        elif len(text) > LIMIT:
            receipt["error"] = "over limit"
            receipt["got"] = len(text)
        else:
            export(text)
            receipt.update(ok=True, chars=len(text))
    except OSError as err:
        receipt["error"] = str(err)
    print(json.dumps(receipt))
    return 0 if receipt["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
