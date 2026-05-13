# Setup — Getting AinaDara live

One-time setup to get the site running locally, on GitHub, and deployed at **ainadara.com**.

## 0. Prerequisites

- macOS (or Linux/Windows — adjust shell commands)
- Python 3 installed (`python3 --version` should work — it's preinstalled on macOS)
- Git installed (`git --version`)
- A GitHub account (you have one)
- ~$10 for the `.com` domain

Optional but recommended:
- **Claude Code** (CLI) — install via `npm install -g @anthropic-ai/claude-code`, then run `claude` in this folder. It'll pick up `CLAUDE.md` automatically.

## 1. Clone or copy the files locally

Move the entire `ainadara/` folder somewhere stable — `~/projects/ainadara/` is fine.

```bash
cd ~/projects/ainadara
ls
# README.md  CLAUDE.md  SETUP.md  index.html  dev.sh  notes/  .gitignore
```

## 2. Test locally first

```bash
chmod +x dev.sh        # one-time, makes the script executable
./dev.sh
```

Open [http://localhost:8000/](http://localhost:8000/) — landing page.  
Open [http://localhost:8000/notes/](http://localhost:8000/notes/) — notes section.

Click the sun/moon icon in the header to toggle dark mode. Press `/` in the notes view to jump to search. Open a note. Browser back works.

Stop the server with `Ctrl+C` when done.

## 3. Initialize Git + push to GitHub

```bash
cd ~/projects/ainadara
git init
git add .
git commit -m "Initial site — landing + notes section"
```

Create a new empty repo on GitHub called **ainadara** (or whatever — `ainadara-site` is fine too). Don't initialize it with a README on GitHub's side.

```bash
git remote add origin git@github.com:YOUR_USERNAME/ainadara.git
git branch -M main
git push -u origin main
```

## 4. Register ainadara.com

Go to **[dash.cloudflare.com](https://dash.cloudflare.com/)** → Domain Registration → Register Domain. Search `ainadara.com`.

**Why Cloudflare Registrar:** they sell `.com` at cost — currently ~$9.77/year. No markup, no upsell, no expiring-renewal-price tricks. The dashboard also gives you free DNS, SSL, and integrates directly with Pages.

(Alternative: Namecheap is also fine. ~$10/year.)

## 5. Connect Cloudflare Pages

Still in Cloudflare dashboard:

1. **Workers & Pages** → **Create** → **Pages** → **Connect to Git**.
2. Authorize GitHub access if it's your first time, select the `ainadara` repo.
3. Build settings:
   - **Framework preset:** None
   - **Build command:** *(leave empty — no build step needed)*
   - **Build output directory:** *(leave empty / `/`)*
   - **Root directory:** *(leave empty)*
4. **Save and Deploy.** First deploy takes about 30 seconds.

You'll get a URL like `ainadara-abc.pages.dev`. Open it to confirm the site is live.

## 6. Point ainadara.com at Pages

1. In Pages → your project → **Custom domains** → **Set up a custom domain**.
2. Enter `ainadara.com`. Cloudflare will auto-configure DNS since the domain is registered with them.
3. Also add `www.ainadara.com` if you want both to work.
4. Wait ~1 minute for SSL to provision.

Visit `https://ainadara.com` — should serve your landing page.

## 7. Start using it

Adding a note from now on:

```bash
cd ~/projects/ainadara
cp notes/_template.md notes/2026-05-12-my-first-real-note.md
$EDITOR notes/2026-05-12-my-first-real-note.md   # or open in VS Code
python3 notes/build.py
git add notes/
git commit -m "Add: my first real note"
git push
```

Cloudflare Pages auto-deploys on push. Refresh `ainadara.com/notes/` in ~30 seconds — the new note is live.

## 8. (Optional) Set up Claude Code

If you installed Claude Code in step 0:

```bash
cd ~/projects/ainadara
claude
```

It'll pick up `CLAUDE.md` automatically and have full context on the design system, voice guidelines, and pending work. You can say things like:

- *"Help me write a note about the Bayesian PK work I'm starting"*
- *"Build out the /vanco section using the existing standalone HTML I have"*
- *"Sketch what the /bcps learning hub could look like"*

It'll match the established design system and voice.

## Troubleshooting

**Notes page shows "Couldn't load notes":**  
Browsers block `fetch()` on `file://`. You must use a local server — run `./dev.sh` and open via `http://localhost:8000/`, not by double-clicking `index.html`.

**Dark mode flashes briefly on load:**  
The init script in `<head>` should prevent this. If it's flashing, make sure the `<script>` block at the top of `<head>` (before any CSS) is intact.

**New note doesn't appear after running build.py:**  
Check the file naming — must be `*.md`, must not start with `_` or `draft-`, must have valid frontmatter (date in `YYYY-MM-DD` format). Hard-refresh the browser (`Cmd+Shift+R` on Mac).

**Cloudflare Pages build fails:**  
Make sure build command and output directory are both empty. There's no build step for this site.
