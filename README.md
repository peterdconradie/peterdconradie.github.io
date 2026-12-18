# Personal Website

A clean, modern personal academic website — plain HTML/CSS/JS, no build step,
ready to publish for free on GitHub Pages (like martenovaere.github.io).

## Customize

All content lives in `index.html`. Search for these placeholders and replace them:

| Placeholder | What to put there |
|---|---|
| `Your Name` | Your name (appears in the nav, hero, footer, and page title) |
| `[Your title] · [Your department] · [Your institution]` | e.g. `Assistant Professor · Department of Economics · Ghent University` |
| Hero bio paragraph | 2–3 sentences about who you are and what you work on |
| `you@example.com` | Your email address (appears twice) |
| `cv.pdf` | Put your CV as `cv.pdf` in this folder, or change the link |
| Social links | Your Google Scholar, GitHub, LinkedIn, Twitter/X URLs |
| Research cards | Your research topics (add or remove `<article class="card">` blocks) |
| News items | Dated updates (add or remove `<li>` entries) |
| Background section | Your story: education, previous positions, grants |
| Office line | Your office address |
| `YN` in the hero card | Your initials (or replace the whole card with a photo: an `<img>` works too) |

Colors and fonts can be tweaked via the CSS variables at the top of `styles.css`.

## Preview locally

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

## Publish on GitHub Pages (free)

1. Create a GitHub account if you don't have one, and note your **username**.
2. Create a **new public repository** named exactly `<username>.github.io`
   (e.g. `janedoe.github.io`).
3. Push this folder's contents to that repo:

   ```bash
   cd personal-website
   git init
   git add .
   git commit -m "Initial commit"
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
- `styles.css` — design (light/dark themes via CSS variables)
- `script.js` — dark-mode toggle and footer year
