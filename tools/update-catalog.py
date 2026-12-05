#!/usr/bin/env python3
"""Refresh generated parts of the catalog after merging new dumps.

    tools/update-catalog.py            # regenerate SHA256SUMS + counts, report gaps
    tools/update-catalog.py --pr 54    # also print draft table rows for PR #54 (needs `gh`)

What it does:
  * rewrites SHA256SUMS for every .bin in the repo
  * updates the image/vendor badges and the "At a glance" image counts in README.md
  * lists .bin files the README doesn't mention yet (rows you still need to add)
  * lists README entries whose file no longer exists
  * lists byte-identical files not yet covered by the "Identical dumps" table

Table rows themselves are written by hand; with --pr it drafts them for you.
"""

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")
SUMS = os.path.join(ROOT, "SHA256SUMS")
REPO = "Zenofex/SoC-BootROMs"

# README "At a glance" anchors that don't match the directory name.
ANCHOR_TO_DIR = {"allwinner-sunxi": "sunxi"}


def find_bins():
    out = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if not d.startswith(".")]
        for name in filenames:
            if name.endswith(".bin"):
                out.append(os.path.relpath(os.path.join(dirpath, name), ROOT))
    return sorted(out)


def sha256(path):
    h = hashlib.sha256()
    with open(os.path.join(ROOT, path), "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fmt_size(n):
    if n % 1024 == 0:
        return f"{n // 1024} KiB"
    if (n + 1) % 1024 == 0:
        return f"{(n + 1) // 1024} KiB − 1"
    return f"{n} B"


def update_readme(text, bins):
    per_vendor = defaultdict(int)
    for b in bins:
        per_vendor[b.split("/", 1)[0]] += 1

    text = re.sub(r"(BootROM_images-)\d+(-)", rf"\g<1>{len(bins)}\g<2>", text)
    text = re.sub(r"(vendors-)\d+(-)", rf"\g<1>{len(per_vendor)}\g<2>", text)

    def glance_row(m):
        anchor = m.group(2)
        vendor = ANCHOR_TO_DIR.get(anchor, anchor)
        if vendor not in per_vendor:
            print(f"  ! At-a-glance row #{anchor} has no matching directory", file=sys.stderr)
            return m.group(0)
        return f"{m.group(1)}{per_vendor[vendor]}{m.group(3)}"

    text = re.sub(r"^(\| \[[^\]]+\]\(#([a-z0-9-]+)\) \| )\d+( \|)", glance_row, text, flags=re.M)

    for vendor in per_vendor:
        anchors = {ANCHOR_TO_DIR.get(a, a) for a in re.findall(r"^\| \[[^\]]+\]\(#([a-z0-9-]+)\) \| \d+", text, flags=re.M)}
        if vendor not in anchors:
            print(f"  ! new vendor directory '{vendor}/' needs an At-a-glance row and a catalog section")
    return text


def report_gaps(text, bins, hashes):
    mentioned = set(re.findall(r"`([^`/\s]+\.bin)`", text))
    missing = []
    for b in bins:
        name = os.path.basename(b)
        # composite MediaTek folders are listed by folder, not by dump-N.bin
        if re.fullmatch(r"dump-\d+\.bin", name):
            folder = os.path.basename(os.path.dirname(b))
            if folder not in text:
                missing.append(b)
        elif name not in mentioned:
            missing.append(b)

    existing = {os.path.basename(b) for b in bins}
    stale = sorted(n for n in mentioned if n not in existing)

    groups = defaultdict(list)
    for b, h in hashes.items():
        groups[h].append(b)
    ident_section = text.split("## Identical dumps", 1)[-1].split("\n## ", 1)[0]
    new_dupes = []
    for files in groups.values():
        if len(files) < 2:
            continue
        stems = [re.sub(r"\.(bootrom\.)?bin$", "", os.path.basename(f)) for f in files]
        if not all(s in ident_section or s.startswith("dump-") for s in stems):
            new_dupes.append(files)

    if missing:
        print("\nNot in README yet (add a catalog row):")
        for b in missing:
            print(f"  + {b}  ({fmt_size(os.path.getsize(os.path.join(ROOT, b)))})")
    if stale:
        print("\nREADME mentions files that don't exist:")
        for n in stale:
            print(f"  - {n}")
    if new_dupes:
        print("\nByte-identical files not in the 'Identical dumps' table:")
        for files in new_dupes:
            print("  = " + ", ".join(sorted(files)))
    if not (missing or stale or new_dupes):
        print("\nREADME covers every dump. Nothing to add.")


def draft_rows(pr):
    try:
        raw = subprocess.run(
            ["gh", "pr", "view", str(pr), "--repo", REPO, "--json", "author,body,files,title"],
            check=True, capture_output=True, text=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError) as e:
        sys.exit(f"could not fetch PR #{pr} with gh: {e}")
    d = json.loads(raw)
    login = d["author"]["login"]
    print(f"\nPR #{pr}: {d['title']}  (by {login})")
    print("-" * 60)
    print((d["body"] or "(no description)").strip())
    print("-" * 60)
    print("Draft rows (fill in Base / Source device / Method from the description above):\n")
    for f in d["files"]:
        path = f["path"]
        if not path.endswith(".bin"):
            continue
        full = os.path.join(ROOT, path)
        size = fmt_size(os.path.getsize(full)) if os.path.exists(full) else "?"
        print(f"{path}:")
        print(f"| `{os.path.basename(path)}` | {size} | — | — | — | "
              f"[{login}](https://github.com/{login}) ([#{pr}](https://github.com/{REPO}/pull/{pr})) |\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pr", type=int, help="print draft catalog rows for this merged PR (uses gh)")
    args = ap.parse_args()

    bins = find_bins()
    hashes = {b: sha256(b) for b in bins}

    with open(SUMS, "w") as f:
        for b in bins:
            f.write(f"{hashes[b]}  {b}\n")
    print(f"SHA256SUMS: {len(bins)} images")

    with open(README) as f:
        text = f.read()
    new = update_readme(text, bins)
    if new != text:
        with open(README, "w") as f:
            f.write(new)
        print("README.md: counts updated")
    else:
        print("README.md: counts already current")

    report_gaps(new, bins, hashes)

    if args.pr:
        draft_rows(args.pr)


if __name__ == "__main__":
    main()
