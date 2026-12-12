# SEO and AEO query map

This map is based on topics and claims already published on karun99.github.io. It describes relevant search intent; it does not claim search volume, ranking, or current visibility. Use Google Search Console and Bing Webmaster Tools to confirm real queries and impressions.

| Search intent | Natural query examples | Best page | Coverage |
| --- | --- | --- | --- |
| Identify the person | who is Sai Karun Nandipati; Sai Karun Nandipati biography; Sai Karun Nandipati India | index.html, about.html, answers.html | Direct identity answer, biography, canonical profile, Person JSON-LD |
| Current employment | where does Sai Karun Nandipati work; Sai Karun Nandipati Assistant Professor; Sai Karun Nandipati Project Manager; Guiding Key Technologies | answers.html, about.html, contact.html | Current academic appointment and project-management role stated consistently; no unconfirmed start dates |
| Project management role | what is Sai Karun Nandipati's role at Guiding Key Technologies; Sai Karun Nandipati Project Manager | answers.html, about.html | Direct answer describing the current Project Manager role without unsupported responsibility claims |
| Technical specialties | Sai Karun Nandipati AI research; Agentic AI researcher; multi-agent systems and RAG | about.html, projects.html, answers.html | Research interests, skills, and linked projects |
| Books and publications | Sai Karun Nandipati books; books on Agentic AI; Foundations of RAG author | works.html, answers.html | Publication index and direct answer |
| Software and open source | Sai Karun Nandipati GitHub projects; S-AI multi-agent framework; Collabuild research pipeline | projects.html, prompts-and-mcp.html | Project descriptions and primary source links |
| Technical skills | Sai Karun Nandipati technical skills; AI and ML skills; fullstack engineering skills | about.html | Static, crawlable Technical DNA categories and skill lists; visualization is optional |
| Learning resources | AI study resources; computer science learning materials; MCP servers by Sai Karun Nandipati | learner-resources.html, prompts-and-mcp.html | Resource catalog and linked tools |
| Research identity | Sai Karun Nandipati ORCID; Google Scholar author ID; INFLIBNET Vidwan 394004; Web of Science PFJ-8914-2025; ResearchGate; Sai Karun Nandipati DOI | Metadata.html, answers.html, works.html | Direct links plus `identifier` PropertyValues for ORCID, Scholar, Vidwan and ResearcherID on every indexable page |
| Contact and collaboration | contact Sai Karun Nandipati; AI research collaboration; technical writing contact | contact.html, services.html | Email, social identity links, and collaboration topics |

## Implementation notes

- Keep query wording in titles, headings, and answers only where it reads naturally and matches the page content. Do not repeat keyword lists in visible copy.
- The owned keyphrase for each page and the identifier ledger are in [`KEYWORD-STRATEGY.md`](KEYWORD-STRATEGY.md); run `python3 tools/seo-keywords.py` and `python3 tools/enrich-identifiers.py --check` to verify both.
- Keep the direct answers consistent with visible page copy and Person/FAQ structured data.
- Use the query reports in Search Console and Bing Webmaster Tools to refine this map after the updated pages have been crawled.
- robots.txt, canonical links, sitemap, semantic headings, internal links, JSON-LD, llms.txt, and llms-full.txt provide discovery and context signals. They cannot guarantee indexing or AI answer inclusion.
