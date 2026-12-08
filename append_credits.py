"""Append one reviewed, release-approved production's source credits to index.html."""
import argparse
import html
import json
import re
from pathlib import Path
from urllib.parse import urlsplit


def append_credits(page, entry):
    match = re.fullmatch(r"(episode|archive-note)-[0-9]{3,}", entry["id"])
    if not match or f'id="{entry["id"]}"' in page:
        raise ValueError("Provide a valid, unused episode or Archive Note ID.")
    marker = f"<!-- append:{match[1]} -->"
    if page.count(marker) != 1:
        raise ValueError("The page must contain exactly one matching append marker.")
    if not entry["title"].strip() or not entry["credits"]:
        raise ValueError("A title and at least one credit are required.")
    heading = match[1].replace("-", " ").title()
    lines = [f'<h3 id="{entry["id"]}">{heading} {entry["id"].rsplit("-", 1)[1]} · {html.escape(entry["title"])}</h3>', "<ul>"]
    for credit in entry["credits"]:
        if not credit["text"].strip():
            raise ValueError("Credit text is required.")
        parts = [html.escape(credit["text"])]
        for link in credit.get("links", []):
            url = urlsplit(link["url"])
            if (url.scheme != "https" or not url.hostname or url.username or url.password
                    or any(char.isspace() for char in link["url"]) or not link["label"].strip()):
                raise ValueError("Use a labeled public HTTPS source or license URL.")
            parts.append(f'<a href="{html.escape(link["url"], quote=True)}">{html.escape(link["label"])}</a>')
        lines.append("<li>" + " · ".join(parts) + "</li>")
    lines.append("</ul>")
    if match[1] == "archive-note":
        page = re.sub(r'<p id="archive-notes-empty">[^<]*</p>\n', "", page)
    return page.replace(marker, "\n".join(lines + [marker]), 1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entry", type=Path, help="Reviewed public credits JSON")
    args = parser.parse_args()
    path = Path(__file__).with_name("index.html")
    try:
        updated = append_credits(path.read_text(encoding="utf-8"),
                                 json.loads(args.entry.read_text(encoding="utf-8")))
    except (ValueError, TypeError, KeyError, OSError) as exc:
        parser.exit(1, f"{exc}\n")
    temporary = path.with_suffix(".tmp")
    temporary.write_text(updated, encoding="utf-8")
    temporary.replace(path)


if __name__ == "__main__":
    main()
