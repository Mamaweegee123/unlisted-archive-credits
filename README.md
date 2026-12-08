# The Unlisted Archive credits

Static source and licensing credits for documentaries and Archive Notes cleared for public release.

Before scheduling a public release, review its credits against the approved production. Save a JSON input outside this repository and run `python3 append_credits.py /path/to/reviewed-credits.json`. Review the index diff and commit only the index.

```json
{
  "id": "episode-007",
  "title": "Episode title",
  "credits": [
    {
      "text": "Asset title, creator, required notices, license, and how it was modified.",
      "links": [
        {"label": "Original asset", "url": "https://example.org/asset"},
        {"label": "License", "url": "https://creativecommons.org/licenses/by/4.0/"}
      ]
    }
  ]
}
```

Use `archive-note-007` for an Archive Note. Stable section links use the ID as the URL fragment. Use only intentionally public source and license URLs. This repository is public in full. Keep private project files and unpublished materials in the Studio. Inline post credits remain where licenses or platform access require them.
