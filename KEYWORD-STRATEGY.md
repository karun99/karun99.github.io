# Keyword strategy & indexing plan — karun99.github.io

**Last updated:** 2026-12-11
**Canonical site:** https://karun99.github.io
**Positioning:** the authoritative, primary-source website for Sai Karun Nandipati — Assistant Professor (Data Science & AI), Project Manager, AI researcher and open-source builder.

## 1. Guardrails

- **No invented demand.** There are no search-volume or difficulty numbers here. Every phrase below matches language already on the site or on a linked primary profile. Validate with Search Console / Bing Webmaster Tools impressions after recrawl, then update [`SEO-AEO-QUERY-MAP.md`](SEO-AEO-QUERY-MAP.md).
- **One intent per page.** Each page owns one cluster; supporting pages link to it with descriptive anchor text. No page tries to rank for every topic.
- **Entities first.** The strongest signal for a person's site is a consistent entity: one `@id`, the same `sameAs` identifiers and the same `identifier` values on every indexable page (enforced by [`tools/enrich-identifiers.py`](tools/enrich-identifiers.py)).
- **Write for people.** Keywords appear in the title, the accessible H1 label, the first paragraph, an FAQ answer and schema — then stop. No keyword lists in visible prose.
- **Only completed work is published.** Research counts and metadata must match the records on the site. Do not publish planned, submitted or unverified entries.

## 2. Keyword clusters

| Cluster | Query intent (examples) | Primary page | Supporting pages | Owned phrase |
|---|---|---|---|---|
| **A. Identity** (highest priority) | `Sai Karun Nandipati`; `who is Sai Karun Nandipati`; `Sai Karun Nandipati biography`; `N S Sai Karun` | `/` (home) | `/about.html`, `/answers.html`, `/Metadata.html` | Sai Karun Nandipati |
| **B. Roles & affiliation** | `where does Sai Karun Nandipati work`; `Sai Karun Nandipati Assistant Professor`; `Sai Karun Nandipati Project Manager`; `Guiding Key Technologies Project Manager` | `/about.html` | `/answers.html`, `/contact.html` | Assistant Professor, Data Science & AI · Project Manager |
| **C. Publications & authorship** | `Sai Karun Nandipati books`; `Agentic AI book author`; `Foundations of RAG`; `Sai Karun Nandipati research papers` | `/works.html` | `/`, `/answers.html`, `/Metadata.html` | 31 books · 9 research papers · 1 peer review |
| **D. Research topics** | `Sai Karun Nandipati agentic AI`; `multi-agent systems researcher`; `human-AI symbiosis`; `RAG research India`; `digital twin research` | `/projects.html` | `/about.html`, `/works.html`, `/answers.html` | Agentic AI · multi-agent systems · RAG · digital twins |
| **E. Open source & tools** | `Sai Karun Nandipati GitHub`; `S-AI multi-agent framework`; `@saikarun/s-ai`; `Collabuild research pipeline`; `MCP servers Sai Karun` | `/projects.html` | `/prompts-and-mcp.html` | Open-source AI projects · S-AI · MCP servers |
| **F. Prompts & MCP** | `AI prompt tools`; `Model Context Protocol servers list`; `Sahaja Prompt`; `Study Bot NSK` | `/prompts-and-mcp.html` | `/projects.html`, `/learner-resources.html` | AI prompts · MCP servers |
| **G. Learning resources** | `AI study material Sai Karun`; `computer science learning resources`; `NRCM tutorials` | `/learner-resources.html` | `/prompts-and-mcp.html`, `/about.html` | AI learning resources |
| **H. Services & contact** | `AI research assistance`; `agentic AI project help`; `academic tutoring AI`; `technical writing Sai Karun`; `contact Sai Karun Nandipati` | `/services.html` | `/contact.html` | Research assistance · tutoring · technical writing |
| **I. Research identity & metadata** | `Sai Karun Nandipati ORCID`; `Google Scholar Sai Karun Nandipati`; `Vidwan 394004`; `Web of Science PFJ-8914-2025`; `Sai Karun Nandipati DOI` | `/Metadata.html` | `/answers.html`, `/works.html` | ORCID · Scholar · Vidwan · ResearcherID · DOI |

**Out of scope on purpose:** generic head terms (`AI`, `machine learning`, `chatbot`), jobs/salary queries, and trend-chasing keywords unrelated to published work. They would bring the wrong intent and dilute the brand cluster.

## 3. Page-by-page on-page map

| Page | Title target | Accessible H1 label | First-paragraph answer | Schema hook |
|---|---|---|---|---|
| `/` | Sai Karun Nandipati \| Assistant Professor & Project Manager | *(visible name)* | Assistant Professor • Project Manager • AI Researcher • Fullstack Engineer | `Person` + `WebSite` with full identifiers |
| `/about.html` | About Sai Karun Nandipati \| Assistant Professor & Project Manager | About Sai Karun Nandipati — Identity & Origin | Biography of Sai Karun Nandipati … | `ProfilePage` → `mainEntity: Person` |
| `/works.html` | Books & Research Papers \| Sai Karun Nandipati | Sai Karun Nandipati books and research papers — Works Library | 41 publications — 31 books, 9 research papers, 1 peer review | `ItemList` + `Book`, `BreadcrumbList` |
| `/Metadata.html` | Research Profile & Metadata Dashboard \| Sai Karun Nandipati | Sai Karun Nandipati research profile and metadata — Live Metadata Explorer | Scholarly identifiers, DOI records, repositories and submission readiness | `ProfilePage` + `Person` with 4 `identifier` values |
| `/projects.html` | 32 Open-Source AI Projects by Sai Karun Nandipati \| GitHub | Sai Karun Nandipati open-source AI projects — System Architecture | Open-source AI projects built by Sai Karun Nandipati | `CollectionPage` + `SoftwareApplication` |
| `/prompts-and-mcp.html` | AI Prompts & MCP Servers by Sai Karun Nandipati \| Live Apps | Sai Karun Nandipati AI prompts and MCP servers — Prompts & MCP | MCP servers published by Sai Karun Nandipati | `FAQPage` + `ItemList` |
| `/learner-resources.html` | Learner Resources \| Sai Karun Nandipati — AI Study Material | Sai Karun Nandipati AI learning resources — Learner Resources | AI study material curated by Sai Karun Nandipati | `ItemList` + `BreadcrumbList` |
| `/services.html` | Services \| Sai Karun Nandipati — AI Research & Tutoring | Sai Karun Nandipati research, tutoring and writing services — Our Services | Available research, project, tutoring and writing services | `Service` (×4) |
| `/contact.html` | Contact Sai Karun Nandipati \| Research & Collaboration | Contact Sai Karun Nandipati — Initialize Uplink | Open to project assistance, research collaborations, tutoring … | `ContactPage` |
| `/answers.html` | Answer-shaped prose + FAQ targeting clusters A, B, C, D, E and I | Sai Karun Nandipati, AI researcher and author — Answers, Identity & SEO/AEO | Direct answers, identity record, verification links | `FAQPage` + `Person` + `WebSite` |

The visible design is unchanged: the search-intent phrase sits in an `sr-only` span inside the existing H1, which is the same accessibility pattern already used elsewhere on the site.

## 4. Identifier ledger — the indexing keys

These are existing identifiers, not new identities. They are emitted as `sameAs` + `identifier` on **all ten** indexable pages and repeated in the `answers.html` FAQ, `llms.txt` and `Metadata.html`.

| Identifier | Value | Canonical URL | Also register/set as homepage on |
|---|---|---|---|
| ORCID | `0009-0007-9218-9750` | https://orcid.org/0009-0007-9218-9750 | ORCID "Website" field |
| Google Scholar author ID | `qD-LRh4AAAAJ` | https://scholar.google.com/citations?user=qD-LRh4AAAAJ | **Scholar profile "Homepage" + current affiliation** |
| Vidwan ID | `394004` | https://vidwan.inflibnet.ac.in/profile/394004 | Vidwan profile URL |
| Web of Science ResearcherID | `PFJ-8914-2025` | https://www.webofscience.com/wos/author/record/PFJ-8914-2025 | Web of Science profile |
| ResearchGate | — | https://www.researchgate.net/profile/Sai-Karun-Nandipati | ResearchGate website field |
| LinkedIn | — | https://www.linkedin.com/in/sai-karun-nandipati-5a96a8b9 | LinkedIn Website field |
| GitHub | `karun99` | https://github.com/karun99 | GitHub profile "Blog" |
| npm | `@saikarun/s-ai` | https://www.npmjs.com/package/@saikarun/s-ai | package author homepage |
| X | `@saikarun` | https://twitter.com/saikarun | — |
| Devpost | `saikarun085` | https://devpost.com/saikarun085 | Devpost Website field |
| Hugging Face | `saikarun` | https://huggingface.co/saikarun | HF profile website |

> Consistency rule: if the affiliation, role or publication count changes, update the visible copy, JSON-LD, `answers.html`, `Metadata.html`, `llms.txt`, **and** the external profiles in the same change. Third-party aggregators that still show the old KBN affiliation should be corrected or left out of `sameAs`, not treated as authoritative.

## 5. Indexing — what is done in the repo

- `robots.txt` allows Googlebot, Bingbot and the major AI/answer crawlers; `Sitemap:` is declared.
- `sitemap.xml` lists the ten canonical pages only; `profile.html` and `seoreport.html` are `noindex` and excluded.
- Every page has a canonical URL, `index, follow`, unique title/description, one H1, and JSON-LD with the same Person identifiers.
- `/llms.txt` (index) and `/llms-full.txt` (generated from the live pages) give answer engines a drift-free text source.
- `tools/audit.py` checks structure; `tools/seo-keywords.py` checks this keyword map; `tools/enrich-identifiers.py --check` checks entity identifiers.

## 6. Indexing — owner actions a repo cannot perform

1. **Google Search Console** — verify the URL-prefix property (file proof already deployed at `/googlebda4ef92b0d56acd.html`), submit `sitemap.xml`, then use URL Inspection → *Request indexing* for `/`, `/answers.html`, `/about.html`, `/works.html`, `/Metadata.html`, `/projects.html`. See [`GSC-SETUP.md`](GSC-SETUP.md).
2. **Bing Webmaster Tools** — import from Search Console or verify separately, submit the same sitemap; this feeds Bing, Copilot and several downstream answer engines.
3. **Other engines** — Yandex and Brave Webmaster Tools accept the same sitemap/robots files; no additional on-page work is needed.
4. **External profiles** — set the official website field everywhere in the identifier ledger, especially Google Scholar. This is the highest-value off-site entity signal.
5. **Measurement** — after recrawl, export Search Console *Queries* and Bing *Search performance*, add real impression-bearing queries to [`SEO-AEO-QUERY-MAP.md`](SEO-AEO-QUERY-MAP.md), and re-run `python3 tools/seo-keywords.py`. Indexing is confirmed only by GSC/Bing URL Inspection or `site:` results — a repo change alone cannot force it.

## 7. Maintenance

| When | Action |
|---|---|
| Every content edit | `python3 tools/sync-llms.py`, `python3 tools/audit.py`, `python3 tools/seo-keywords.py` |
| Identity or role change | Update all ten pages, `llms.txt`, `Metadata.html`, the query map and external profiles together |
| Monthly | Check GSC/Bing queries; promote real queries into the cluster table; prune phrases with no impressions |
| Quarterly | Re-check that every `sameAs` URL still resolves and still describes the same person |
