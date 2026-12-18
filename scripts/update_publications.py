#!/usr/bin/env python3
"""Fill the journal-article list in index.html from UGent Biblio.

Fetches the Biblio JSON export for Peter Conradie, keeps published journal
articles, and writes the most recent ones between the BIBLIO:START / BIBLIO:END markers in
index.html. Standard library only, so it runs as-is in GitHub Actions.

Usage: python3 scripts/update_publications.py [path/to/index.html]
"""

import html
import json
import re
import sys
import urllib.request
from pathlib import Path

PERSON_ID = "9308A390-4349-11E3-90BB-673911BDE39D"
EXPORT_URL = f"https://biblio.ugent.be/person/{PERSON_ID}/publication/export?format=json"
MY_LAST_NAME = "Conradie"
MAX_ARTICLES = 5  # show only the most recent articles

START = "<!-- BIBLIO:START -->"
END = "<!-- BIBLIO:END -->"

SMALL_WORDS = {"a", "an", "and", "as", "at", "by", "for", "in", "of", "on", "or", "the", "to", "van", "voor", "en"}


def fetch_records(url: str) -> list[dict]:
    req = urllib.request.Request(url, headers={"User-Agent": "personal-website-publications/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        text = resp.read().decode("utf-8")
    # The export is JSON Lines: one record per line.
    return [json.loads(line) for line in text.splitlines() if line.strip()]


def title_case(name: str) -> str:
    """Biblio stores journal names in capitals; turn them into title case."""
    words = name.lower().split()
    out = []
    for i, word in enumerate(words):
        if i > 0 and word in SMALL_WORDS:
            out.append(word)
        else:
            out.append("-".join(part[:1].upper() + part[1:] for part in word.split("-")))
    return " ".join(out)


def format_author(author: dict) -> str:
    last = author.get("last_name") or author.get("name", "")
    first = author.get("first_name", "")
    initials = " ".join(f"{p[0]}." for p in re.split(r"[\s]+", first) if p)
    name = html.escape(f"{last}, {initials}" if initials else last)
    if last == MY_LAST_NAME:
        name = f"<strong>{name}</strong>"
    return name


def format_record(rec: dict) -> str:
    authors = ", ".join(format_author(a) for a in rec.get("author", []))
    title = html.escape(re.sub(r"\s+:\s+", ": ", rec["title"]).strip())
    dois = rec.get("doi") or []
    url = f"https://doi.org/{dois[0]}" if dois else rec.get("handle", "")
    journal = title_case((rec.get("parent") or {}).get("title", ""))
    volume = rec.get("volume")
    venue = f"<em>{html.escape(journal)}</em>" if journal else ""
    if volume:
        venue += f" {html.escape(str(volume))}"
    return (
        "        <li>\n"
        f"          <span class=\"news-date\">{html.escape(rec['year'])}</span>\n"
        "          <span class=\"news-text\">\n"
        f"            {authors},\n"
        f"            <a href=\"{html.escape(url)}\" target=\"_blank\" rel=\"noopener\">{title}</a>.\n"
        f"            {venue}.\n"
        "          </span>\n"
        "        </li>"
    )


def main() -> int:
    index = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "index.html")
    records = fetch_records(EXPORT_URL)
    articles = [
        r for r in records
        if r.get("type") == "journalArticle"
        and r.get("publication_status") == "published"
        and r.get("status") == "public"
    ]
    if not articles:
        print("No journal articles found in the Biblio export; leaving index.html unchanged.", file=sys.stderr)
        return 1
    articles.sort(key=lambda r: (r.get("year", ""), r.get("date_created", "")), reverse=True)
    articles = articles[:MAX_ARTICLES]

    block = "\n".join(format_record(r) for r in articles)
    page = index.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(page):
        print(f"Markers {START} / {END} not found in {index}.", file=sys.stderr)
        return 1
    new_page = pattern.sub(lambda _: f"{START}\n{block}\n        {END}", page)
    if new_page != page:
        index.write_text(new_page, encoding="utf-8")
        print(f"Updated {index} with {len(articles)} journal articles.")
    else:
        print("Publications already up to date.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
