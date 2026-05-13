# AinaDara

> Clinical pharmacy, in code. Tools, learning material, working notes.

A personal workshop for clinical pharmacy software, study material, and working notes — by [Olaiya Aina, PharmD](https://ainadara.com).

Live at **[ainadara.com](https://ainadara.com)** (once deployed).

## What's here

- **Landing page** (`/index.html`) — the home page, links to the four sections below.
- **Notes** (`/notes/`) — search-first markdown notebook with RSS feed.
- **Vanco** (`/vanco/`) — *pending* — AUC-first vancomycin TDM calculator, validated against 540 patients.
- **BCPS** (`/bcps/`) — *pending* — Learning hub for the Board Certified Pharmacotherapy Specialist exam.
- **ICU** (`/icu/`) — *pending* — LLM-assisted reasoning layer for ICU pharmacotherapy.

## Run locally

```bash
./dev.sh
```

Then open [http://localhost:8000/](http://localhost:8000/).

(Equivalent to `python3 -m http.server 8000` from the repo root. A local server is required because the notes reader uses `fetch()` to load `.md` files, which browsers block on `file://`.)

## Add a note

```bash
cp notes/_template.md notes/2026-05-12-my-note.md
$EDITOR notes/2026-05-12-my-note.md
python3 notes/build.py
```

See `notes/_README.md` for details.

## Tech stack

Vanilla HTML, CSS, JS. No build step except a small Python script for regenerating the notes manifest and RSS feed. Hosted on Cloudflare Pages, source on GitHub.

For full project context — design system, voice guidelines, conventions — see [`CLAUDE.md`](./CLAUDE.md).

For first-time setup (domain, GitHub, Cloudflare Pages) see [`SETUP.md`](./SETUP.md).
