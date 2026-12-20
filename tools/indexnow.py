#!/usr/bin/env python3
"""Submits the changed pages of carbure.org to IndexNow (Bing, Yandex, Seznam, Naver...).

Run by the Docs workflow once the site is deployed. The key is the name of the file
docs/<key>.txt, published at the root of the site, which proves that the site owns it.

Usage:
  tools/indexnow.py <base revision>   pages whose Markdown changed since that revision (the
                                      last deployed commit); every
                                      page if the theme (overrides/) or mkdocs.yml changed
  tools/indexnow.py --all             every page
  add --dry-run to print the addresses without submitting them
"""

import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

SITE = "https://carbure.org/"
ENDPOINT = "https://api.indexnow.org/indexnow"
DOCS = Path("docs")


def url_of(path: str):
    """Address of a Markdown page of docs/, None for any other file."""
    match = re.fullmatch(r"docs/(?:(.+)/)?([^/]+?)(\.en)?\.md", path)
    if not match:
        return None
    folder, name, english = match.groups()
    parts = (["en"] if english else []) + ([folder] if folder else []) + ([] if name == "index" else [name])
    return SITE + "".join(part + "/" for part in parts)


def kept_out(path: str) -> bool:
    """Pages with `noindex: true` in their front matter are not submitted."""
    file = Path(path)
    if not file.is_file():
        return False  # a removed page is submitted too: the search engines drop it
    text = file.read_text(encoding="utf-8")
    front = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return bool(front and re.search(r"^noindex:\s*true\s*$", front.group(1), re.M))


def all_pages():
    return sorted(str(path) for path in DOCS.rglob("*.md"))


def changed_pages(base: str):
    try:
        changed = subprocess.run(
            ["git", "diff", "--name-only", f"{base}..HEAD"],
            capture_output=True, text=True, check=True,
        ).stdout.split()
    except subprocess.CalledProcessError:
        print(f"Revision {base} unknown: every page is submitted")
        return all_pages()
    if any(path == "mkdocs.yml" or path.startswith("overrides/") for path in changed):
        return all_pages()
    return [path for path in changed if path.startswith("docs/")]


def main(args):
    dry_run = "--dry-run" in args
    args = [arg for arg in args if arg != "--dry-run"]
    if len(args) != 1:
        sys.exit(__doc__)
    pages = all_pages() if args[0] == "--all" else changed_pages(args[0])
    urls = sorted({url for path in pages if not kept_out(path) and (url := url_of(path))})
    if not urls:
        print("No page changed")
        return
    keys = [path.stem for path in DOCS.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", path.stem)]
    if len(keys) != 1:
        sys.exit(f"Expected one IndexNow key file docs/<32 hex>.txt, found {len(keys)}")
    print("\n".join(urls))
    if dry_run:
        return
    body = {
        "host": SITE.split("/")[2],
        "key": keys[0],
        "keyLocation": f"{SITE}{keys[0]}.txt",
        "urlList": urls,
    }
    request = urllib.request.Request(
        ENDPOINT, data=json.dumps(body).encode(), method="POST",
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            print(f"IndexNow: {len(urls)} addresses submitted (HTTP {response.status})")
    except urllib.error.HTTPError as error:
        sys.exit(f"::error title=IndexNow::HTTP {error.code} {error.reason}: {error.read().decode(errors='replace')}")


if __name__ == "__main__":
    main(sys.argv[1:])
