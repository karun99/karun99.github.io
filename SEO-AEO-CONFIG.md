# SEO / AEO Configuration — karun99.github.io

**Last updated:** 2026-12-04  
**Site:** https://karun99.github.io  
**Primary target query:** "Sai Karun Nandipati" / "who is Sai Karun Nandipati" / "Sai Karun Nandipati research profile"

---

## 1. Canonical Identity

| Field              | Value |
|--------------------|-------|
| Full name          | Sai Karun Nandipati |
| Also known as      | Sai Karun, Saikarun, Karun Nandipati, N.S. Sai Karun |
| Current role 1     | Assistant Professor, Department of Data Science & Artificial Intelligence, P.B. Siddhartha College of Arts and Science, Vijayawada |
| Current role 2     | Project Manager, Guiding Key Technologies |
| Previous role      | Assistant Professor, KBN College (2023–2026) |
| ORCID              | 0009-0007-9218-9750 |
| Google Scholar     | https://scholar.google.com/citations?user=qD-LRh4AAAAJ |
| Vidwan ID          | 394004 |
| GitHub             | https://github.com/karun99 |
| LinkedIn           | https://www.linkedin.com/in/sai-karun-nandipati-5a96a8b9 |
| ResearchGate       | https://www.researchgate.net/profile/Sai-Karun-Nandipati |
| Email              | saikarun085@gmail.com |
| Official website   | https://karun99.github.io |

---

## 2. Required sameAs Array (use on every Person schema)

```json
"sameAs": [
  "https://orcid.org/0009-0007-9218-9750",
  "https://github.com/karun99",
  "https://www.linkedin.com/in/sai-karun-nandipati-5a96a8b9",
  "https://www.researchgate.net/profile/Sai-Karun-Nandipati",
  "https://scholar.google.com/citations?user=qD-LRh4AAAAJ",
  "https://vidwan.inflibnet.ac.in/profile/394004",
  "https://www.npmjs.com/package/@saikarun/s-ai"
]
```

---

## 3. Core Pages Priority

| Priority | URL | Purpose | lastmod frequency |
|----------|-----|---------|-------------------|
| 1.0 | / | Homepage / Identity | weekly |
| 0.9 | /answers.html | AEO hub + FAQ | monthly |
| 0.9 | /prompts-and-mcp.html | MCP catalog + downloadable skill guides | weekly |
| 0.9 | /about.html | Full biography | monthly |
| 0.9 | /works.html | Publications | weekly |
| 0.9 | /projects.html | Open-source work | weekly |
| 0.8 | /services.html | Services | monthly |
| 0.8 | /learner-resources.html | Learning resources | monthly |
| 0.8 | /contact.html | Contact | monthly |
| 0.8 | /Metadata.html | Research profile, scholarly identifiers and metadata dashboard | weekly |

**Non-indexed pages (must stay `noindex, follow` and must NOT appear in `sitemap.xml`):**

| URL | Why |
|-----|-----|
| /profile.html | Duplicate resume view → canonicalized to `/` |
| /seoreport.html | Internal audit report → canonicalized to `/answers.html` |

> Rule: every page in `sitemap.xml` must be `index, follow`. Every `noindex` page must
> declare a canonical pointing at the page that should rank instead.

---

## 4. Indexing Checklist (Owner Action)

> Step-by-step instructions and the `github.io` DNS caveat: **`GSC-SETUP.md`**.
> Use a **URL-prefix** property + HTML-tag verification
> (`python3 tools/gsc-verify.py --token "…"`). A Domain property cannot be
> verified because the `github.io` DNS zone is not yours.

- [ ] Verify property in **Google Search Console** (URL prefix, HTML tag)
- [ ] Submit `https://karun99.github.io/sitemap.xml`
- [ ] Request indexing for `/`, `/answers.html`, `/about.html`
- [ ] Verify property in **Bing Webmaster Tools**
- [ ] Submit the same sitemap to Bing
- [ ] Add https://karun99.github.io as Homepage / Website on:
  - [ ] Google Scholar
  - [ ] ORCID
  - [ ] Vidwan
  - [ ] ResearchGate
  - [ ] LinkedIn
  - [ ] Amazon Author page

---

## 5. Content Rules

- First paragraph of every major page must be a self-contained answer to “Who is Sai Karun Nandipati?”
- Keep book count consistent (currently “more than 30” / 31 on works page)
- Never mark a page as `noindex` if it is listed in sitemap.xml
- After any content change → run `python3 tools/sync-llms.py`

---

## 6. robots.txt Key Directives

- Explicitly allow: GPTBot, ClaudeBot, PerplexityBot, Google-Extended, CopilotBot, OAI-SearchBot, ChatGPT-User, anthropic-ai, etc.
- Sitemap: `https://karun99.github.io/sitemap.xml`

---

## 7. Maintenance Cadence

| Frequency | Action |
|-----------|--------|
| Every content change | Regenerate llms-full.txt + validate JSON-LD |
| Monthly | Re-check external profiles for consistency |
| After job/publication change | Update identity facts across site + external profiles together |

---

## 8. Static Asset Serving (GitHub Pages)

- `.nojekyll` **must exist at repo root** so GitHub Pages serves `assets/skills/*.md` as
  raw `text/markdown` instead of running them through Jekyll.
- `assets/skills/` holds the 19 agent-skill downloads linked from
  `/prompts-and-mcp.html#skill-downloads`. These are documentation files only — no
  executable code, no credentials.
- Verify after deploy:
  `curl -sI https://karun99.github.io/assets/skills/<slug>.md` → `200`, not `404`.
- `llms.txt` and `llms-full.txt` reference the downloads so answer engines can find them.

---

## 9. Security & Secrets Policy

- **No secrets in the repo, ever.** This is a public GitHub Pages site.
- `.mcp.json` is git-ignored because it references developer-machine commands and
  `${GLAMA_API_KEY}`. Never commit it, and never inline a real key into it.
- API keys are supplied at runtime via environment variables; nothing is committed.
- `.gitignore` must keep covering `.mcp.json`, `.env*`, editor/OS noise, and Python caches.
- History has been scanned for `ghp_`, `github_pat_`, `AKIA`, `sk-`, `glpat-` and private-key
  blocks — all clear as of 2026-10-26. Re-run the scan before any large publish:
  `git grep -nIE "(ghp_|github_pat_|AKIA|sk-|glpat-|BEGIN .*PRIVATE KEY)"`
- Credentials live only in `~/.git-credentials` on the authoring machine (mode `0600`),
  never in the working tree.
- Any accidental secret commit is treated as a rotation event: revoke, rotate, then rewrite
  history — deleting the file alone is not sufficient.

---

**File purpose:** Single source of truth for SEO/AEO decisions.  
Keep this file updated whenever identity facts or priorities change.


## 10. Research identity and evidence links

The research profile page is the canonical hub for scholarly identifiers and research repositories: https://karun99.github.io/Metadata.html

- ORCID: https://orcid.org/0009-0007-9218-9750
- Google Scholar: https://scholar.google.com/citations?user=qD-LRh4AAAAJ
- INFLIBNET Vidwan: https://vidwan.inflibnet.ac.in/profile/394004
- ResearchGate: https://www.researchgate.net/profile/Sai-Karun-Nandipati
- GitHub research repositories: https://github.com/karun99
- Persistent research records: https://doi.org/10.13140/RG.2.2.30217.35681 and https://doi.org/10.5281/zenodo.24271366

DOI records and profile links must not be presented as proof of journal acceptance or publication.
