#!/usr/bin/env python3
"""
AinaDara notes build script.
Run from anywhere:  python3 /path/to/notes/build.py

Does two things:
  1. Scans the notes folder for *.md files (skips files starting with _ or draft-)
  2. Updates notes.json with the file list
  3. Generates feed.xml in RSS 2.0 format from the markdown frontmatter

Stdlib only. No dependencies.
"""

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape

# ─── Configurable ────────────────────────────────────────────────
SITE_URL         = "https://ainadara.com"
FEED_TITLE       = "AinaDara — Notes"
FEED_DESCRIPTION = "Working notes on pharmacotherapy, vibe coding, finance, and whatever else has my attention."
FEED_AUTHOR      = "Olaiya Aina"
FEED_EMAIL       = "hello@ainadara.com"

# ─── Paths ───────────────────────────────────────────────────────
NOTES_DIR = Path(__file__).resolve().parent
MANIFEST  = NOTES_DIR / "notes.json"
FEED      = NOTES_DIR / "feed.xml"


def parse_frontmatter(text):
    """Parse YAML-ish frontmatter between --- markers. Returns (meta dict, body)."""
    m = re.match(r'^---\s*\n(.*?)\n---\s*\n?(.*)$', text, re.DOTALL)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).split('\n'):
        if ':' not in line:
            continue
        key, _, val = line.partition(':')
        key = key.strip()
        val = val.strip()
        if (val.startswith('"') and val.endswith('"')) or \
           (val.startswith("'") and val.endswith("'")):
            val = val[1:-1]
        if key == 'tags':
            val = re.sub(r'^\[|\]$', '', val)
            val = [t.strip().strip("'\"") for t in val.split(',') if t.strip()]
        meta[key] = val
    return meta, m.group(2)


def md_to_text(md):
    """Rough markdown-to-plaintext for feed descriptions."""
    text = re.sub(r'^---.*?---\s*', '', md, flags=re.DOTALL)
    text = re.sub(r'```.*?```', '', text, flags=re.DOTALL)
    text = re.sub(r'^#+\s+', '', text, flags=re.MULTILINE)
    text = re.sub(r'[*_`~]', '', text)
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
    text = re.sub(r'^>\s*', '', text, flags=re.MULTILINE)
    text = re.sub(r'\n+', ' ', text)
    return text.strip()


def to_rfc822(date_str):
    """Convert YYYY-MM-DD → RFC 822 pubDate string."""
    try:
        d = datetime.strptime(str(date_str), "%Y-%m-%d").replace(tzinfo=timezone.utc)
    except (TypeError, ValueError):
        d = datetime.now(timezone.utc)
    return d.strftime("%a, %d %b %Y 00:00:00 +0000")


def is_publishable(filename):
    """Skip drafts and meta files."""
    return (
        filename.endswith('.md')
        and not filename.startswith('_')
        and not filename.startswith('draft-')
    )


def main():
    # 1. Scan folder for publishable notes
    md_files = sorted([f.name for f in NOTES_DIR.glob('*.md') if is_publishable(f.name)])

    notes = []
    for filename in md_files:
        path = NOTES_DIR / filename
        text = path.read_text(encoding='utf-8')
        meta, content = parse_frontmatter(text)
        notes.append({
            'file':        filename,
            'title':       meta.get('title', filename.replace('.md', '')),
            'date':        meta.get('date', ''),
            'tags':        meta.get('tags', []) if isinstance(meta.get('tags'), list) else [],
            'description': md_to_text(content),
        })

    # Sort newest first by frontmatter date
    notes.sort(key=lambda n: n['date'], reverse=True)

    # 2. Update manifest
    manifest = [n['file'] for n in notes]
    MANIFEST.write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    print(f"✓ Wrote notes.json ({len(manifest)} note{'s' if len(manifest) != 1 else ''})")

    # 3. Generate RSS feed
    items = []
    for n in notes:
        link = f"{SITE_URL}/notes/?n={n['file']}"
        excerpt = n['description'][:400]
        if len(n['description']) > 400:
            excerpt += '…'
        categories = '\n'.join(f"    <category>{escape(t)}</category>" for t in n['tags'])
        items.append(f"""  <item>
    <title>{escape(n['title'])}</title>
    <link>{link}</link>
    <guid isPermaLink="true">{link}</guid>
    <pubDate>{to_rfc822(n['date'])}</pubDate>
{categories}
    <description>{escape(excerpt)}</description>
  </item>""")

    now = datetime.now(timezone.utc).strftime("%a, %d %b %Y %H:%M:%S +0000")

    feed_xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>{escape(FEED_TITLE)}</title>
  <link>{SITE_URL}/notes/</link>
  <atom:link href="{SITE_URL}/notes/feed.xml" rel="self" type="application/rss+xml" />
  <description>{escape(FEED_DESCRIPTION)}</description>
  <language>en-us</language>
  <lastBuildDate>{now}</lastBuildDate>
  <managingEditor>{FEED_EMAIL} ({FEED_AUTHOR})</managingEditor>
{chr(10).join(items)}
</channel>
</rss>
"""
    FEED.write_text(feed_xml, encoding='utf-8')
    print(f"✓ Wrote feed.xml ({len(notes)} item{'s' if len(notes) != 1 else ''})")


if __name__ == '__main__':
    main()
