#!/usr/bin/env python3
"""Check the on-page keyword map, entity identifiers and discovery files.

This is the executable form of KEYWORD-STRATEGY.md: it fails when a page drifts
away from the keyphrase it owns, when its Person schema loses an identifier, or
when the sitemap/robots/AEO files stop advertising the canonical pages.

    python3 tools/seo-keywords.py    # report and exit non-zero on failure
"""
from __future__ import annotations

import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://karun99.github.io"
PERSON_ID = f"{SITE}/#person"

# page -> (fragment expected in <title>, fragment expected inside <h1>)
MAP = {
    "index.html": ("Sai Karun Nandipati | Assistant Professor & Project Manager", "Sai Karun"),
    "about.html": ("About Sai Karun Nandipati", "About Sai Karun Nandipati"),
    "works.html": ("Books & Research Papers | Sai Karun Nandipati", "Sai Karun Nandipati books and research papers"),
    "Metadata.html": ("Research Profile & Metadata Dashboard | Sai Karun Nandipati", "Sai Karun Nandipati research profile and metadata"),
    "projects.html": ("Open-Source AI Projects by Sai Karun Nandipati", "Sai Karun Nandipati open-source AI projects"),
    "services.html": ("Services | Sai Karun Nandipati", "Sai Karun Nandipati research, tutoring and writing services"),
    "learner-resources.html": ("Learner Resources | Sai Karun Nandipati", "Sai Karun Nandipati AI learning resources"),
    "prompts-and-mcp.html": ("AI Prompts & MCP Servers by Sai Karun Nandipati", "Sai Karun Nandipati AI prompts and MCP servers"),
    "answers.html": ("Sai Karun Nandipati", "Sai Karun Nandipati, AI researcher and author"),
    "contact.html": ("Contact Sai Karun Nandipati", "Contact Sai Karun Nandipati"),
}

IDENTIFIER_VALUES = {
    "0009-0007-9218-9750", "qD-LRh4AAAAJ", "394004", "PFJ-8914-2025",
}
REQUIRED_SAME_AS = {
    "https://orcid.org/0009-0007-9218-9750",
    "https://github.com/karun99",
    "https://scholar.google.com/citations?user=qD-LRh4AAAAJ",
    "https://vidwan.inflibnet.ac.in/profile/394004",
    "https://www.webofscience.com/wos/author/record/PFJ-8914-2025",
}
REQUIRED_TOPICS = {"Agentic AI", "Multi-Agent Systems", "Retrieval-Augmented Generation", "Model Context Protocol"}

results: list[str] = []


def check(condition: bool, label: str) -> None:
    if not condition:
        results.append(label)


def walk(node):
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from walk(value)
    elif isinstance(node, list):
        for value in node:
            yield from walk(value)


def person_nodes(text: str) -> list[dict]:
    people: list[dict] = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', text, re.S):
        doc = json.loads(m.group(1))
        people += [n for n in walk(doc) if n.get("@type") == "Person"]
    return people


def main() -> int:
    titles: dict[str, str] = {}
    descriptions: dict[str, str] = {}

    for name, (want_title, want_h1) in MAP.items():
        text = (ROOT / name).read_text(encoding="utf-8")
        title = html.unescape(re.search(r"<title>(.*?)</title>", text, re.S).group(1))
        desc_m = re.search(r'<meta name="description"\s+content="(.*?)"', text, re.S)
        check(desc_m is not None, f"{name}: missing meta description")
        desc = html.unescape(desc_m.group(1)) if desc_m else ""
        titles[name], descriptions[name] = title, desc

        check(want_title in title, f"{name}: title missing {want_title!r} -> {title!r}")
        check(40 <= len(title) <= 70, f"{name}: title length {len(title)} outside 40-70")
        check(120 <= len(desc) <= 165, f"{name}: description length {len(desc)} outside 120-165")
        check(f'rel="canonical" href="{SITE}/' in text, f"{name}: canonical missing")
        check(re.search(r'name="robots" content="index, follow\b', text) is not None,
              f"{name}: not index,follow")

        h1 = re.search(r"<h1[^>]*>(.*?)</h1>", text, re.S)
        check(h1 is not None, f"{name}: no h1")
        if h1:
            h1_text = html.unescape(re.sub(r"<[^>]+>", "", h1.group(1))).strip()
            check(want_h1 in h1_text, f"{name}: h1 missing {want_h1!r} -> {h1_text[:80]!r}")

        # one Person entity per page, with the complete identifier record
        try:
            people = person_nodes(text)
        except json.JSONDecodeError as exc:
            check(False, f"{name}: invalid JSON-LD ({exc})")
            continue
        check(len(people) == 1, f"{name}: expected 1 Person node, found {len(people)}")
        if people:
            p = people[0]
            check(p.get("@id") == PERSON_ID, f"{name}: Person @id is not canonical")
            check(REQUIRED_SAME_AS <= set(p.get("sameAs", [])), f"{name}: incomplete sameAs")
            ids = {i.get("value") for i in p.get("identifier", []) if isinstance(i, dict)}
            check(IDENTIFIER_VALUES <= ids, f"{name}: incomplete identifier PropertyValues")
            check(REQUIRED_TOPICS <= set(p.get("knowsAbout", [])), f"{name}: incomplete knowsAbout")

    check(len(set(titles.values())) == len(titles), "duplicate page titles")
    check(len(set(descriptions.values())) == len(descriptions), "duplicate page descriptions")

    # sitemap <-> indexable page set
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    root = ET.parse(ROOT / "sitemap.xml").getroot()
    urls = [node.findtext("s:loc", namespaces=ns) or "" for node in root.findall("s:url", ns)]
    expected_urls = {f"{SITE}/"} | {f"{SITE}/{name}" for name in MAP if name != "index.html"}
    check(set(urls) == expected_urls, f"sitemap URL set differs: {set(urls) ^ expected_urls}")
    for node in root.findall("s:url", ns):
        url = node.findtext("s:loc", namespaces=ns) or ""
        check(bool(node.findtext("s:lastmod", namespaces=ns)), f"sitemap: no lastmod for {url}")
    for blocked in ("profile.html", "seoreport.html"):
        blocked_text = (ROOT / blocked).read_text(encoding="utf-8")
        check(f"{SITE}/{blocked}" not in urls, f"sitemap lists noindex page {blocked}")
        check('name="robots" content="noindex' in blocked_text, f"{blocked}: expected noindex")

    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    for agent in ("Googlebot", "Bingbot", "GPTBot", "ClaudeBot", "PerplexityBot"):
        check(re.search(rf"User-agent:\s*{agent}\b", robots) is not None, f"robots.txt: missing {agent}")
    check(f"Sitemap: {SITE}/sitemap.xml" in robots, "robots.txt: sitemap declaration missing")

    llms = (ROOT / "llms.txt").read_text(encoding="utf-8")
    for token in ("0009-0007-9218-9750", "PFJ-8914-2025", "qD-LRh4AAAAJ",
                  "394004", "/sitemap.xml", "Preferred citation",
                  "https://karun99.github.io/Metadata.html"):
        check(token in llms, f"llms.txt: missing {token}")

    if results:
        for label in results:
            print("FAIL:", label)
        print(f"\n{len(results)} check(s) failed")
        return 1
    print(f"keyword map, identifiers and discovery files OK ({len(MAP)} pages)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
