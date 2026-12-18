# Personal Website

A clean, modern personal academic website — plain HTML/CSS/JS, no build step,
ready to publish for free on GitHub Pages (like martenovaere.github.io).

## Current state

Most content is already filled in for **dr. Peter Conradie** (senior researcher,
imec-mict-UGent, Ghent University), based on his public UGent page and
Google Scholar profile. Publication details were gathered via web search —
**double-check titles, years and venues before publishing.**

Still to fill in (search for `[...]` or placeholder links in `index.html`):

| Placeholder | What to put there |
|---|---|
| `cv.pdf` link | Put your CV as `cv.pdf` in this folder, or change the link |
| GitHub / LinkedIn URLs | Your profile URLs (currently point to the homepages) |
| News items | Dated updates — replace the two `[Month Year]` placeholders |
| Office line | Your office address |

## Customize further

- Colors and fonts: CSS variables at the top of `styles.css`
  (imec house style: white background, imec purple `#90298D` accent,
  dark grey `#3C3C3B` text, Gill Sans MT)
- Design is intentionally minimal: no rounded corners, shadows or gradients
- Sections: add/remove `<section>` blocks in `index.html` (keep the matching nav link in sync)

## Preview locally

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

## Publish on GitHub Pages (free)

1. Create a GitHub account if you don't have one, and note your **username**.
2. Create a **new public repository** named exactly `<username>.github.io`
   (e.g. `peterconradie.github.io`).
3. Push this folder's contents to that repo:

   ```bash
   cd personal-website
   git add .
   git commit -m "Update content"
   git branch -M main
   git remote add origin https://github.com/<username>/<username>.github.io.git
   git push -u origin main
   ```

4. Go to the repo on GitHub → **Settings → Pages** → under "Build and deployment",
   set **Source** to "Deploy from a branch", branch `main`, folder `/ (root)` → **Save**.
5. Wait 1–2 minutes. Your site is live at **https://`<username>`.github.io/**

After that, every `git push` updates the site automatically.

## Files

- `index.html` — all content
- `styles.css` — design (imec house style, minimal)
- `script.js` — footer year
