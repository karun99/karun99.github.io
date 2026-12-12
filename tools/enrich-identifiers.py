#!/usr/bin/env python3
"""Put the same entity identifiers on every indexable page.

Search and answer engines resolve a person by consistent identifiers, not by
repeating a name. This script emits the identifiers already published by the
site and its linked primary profiles as JSON-LD:

  * sameAs     -> canonical URLs that describe the same person
  * identifier -> PropertyValue records for the literal research IDs
  * knowsAbout -> the site's topical keywords, so entity and topic meet

It is idempotent: run it again after editing a page and nothing changes unless
the identity record itself changed.

    python3 tools/enrich-identifiers.py           # rewrite pages
    python3 tools/enrich-identifiers.py --check   # exit 1 if out of date
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://karun99.github.io"
PERSON_ID = f"{SITE}/#person"

PAGES = [
    "index.html", "about.html", "works.html", "Metadata.html", "projects.html",
    "services.html", "learner-resources.html", "prompts-and-mcp.html",
    "answers.html", "contact.html",
]

# Only identifiers that are already published on the site or on a primary
# profile owned by the person. Order is stable so the diff is reviewable.
SAME_AS = [
    "https://orcid.org/0009-0007-9218-9750",
    "https://scholar.google.com/citations?user=qD-LRh4AAAAJ",
    "https://vidwan.inflibnet.ac.in/profile/394004",
    "https://www.webofscience.com/wos/author/record/PFJ-8914-2025",
    "https://www.researchgate.net/profile/Sai-Karun-Nandipati",
    "https://www.linkedin.com/in/sai-karun-nandipati-5a96a8b9",
    "https://github.com/karun99",
    "https://www.npmjs.com/package/@saikarun/s-ai",
    "https://twitter.com/saikarun",
    "https://devpost.com/saikarun085",
    "https://huggingface.co/saikarun",
]

IDENTIFIERS = [
    {"@type": "PropertyValue", "propertyID": "ORCID",
     "value": "0009-0007-9218-9750", "url": "https://orcid.org/0009-0007-9218-9750"},
    {"@type": "PropertyValue", "propertyID": "Google Scholar author ID",
     "value": "qD-LRh4AAAAJ",
     "url": "https://scholar.google.com/citations?user=qD-LRh4AAAAJ"},
    {"@type": "PropertyValue", "propertyID": "Vidwan ID", "value": "394004",
     "url": "https://vidwan.inflibnet.ac.in/profile/394004"},
    {"@type": "PropertyValue", "propertyID": "Web of Science ResearcherID",
     "value": "PFJ-8914-2025",
     "url": "https://www.webofscience.com/wos/author/record/PFJ-8914-2025"},
]

# Entity topics, not a keyword list injected into prose.
KNOWS_ABOUT = [
    "Agentic AI", "Multi-Agent Systems", "Generative AI",
    "Retrieval-Augmented Generation", "Large Language Models",
    "Human-AI Symbiosis", "Machine Learning", "Deep Learning",
    "Digital Twins", "AI Education", "Fullstack Engineering",
    "Model Context Protocol",
]

BLOCK = re.compile(r'(<script type="application/ld\+json">\s*)(.*?)(\s*</script>)', re.S)


def walk(node):
    """Yield every dict in a JSON document, including nested mainEntity nodes."""
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from walk(value)
    elif isinstance(node, list):
        for item in node:
            yield from walk(item)


def norm(url: str) -> str:
    """Treat profile URLs with and without a trailing slash as the same link."""
    return url.rstrip("/")


def merge_unique(old, new):
    result: list[str] = []
    seen: set[str] = set()
    for item in list(old or []) + list(new):
        key = norm(item) if isinstance(item, str) else item
        if key not in seen:
            seen.add(key)
            result.append(item)
    return result


def enrich_person(person: dict) -> bool:
    changed = False
    for key, value in (
        ("@id", PERSON_ID),
        ("sameAs", merge_unique(person.get("sameAs"), SAME_AS)),
        ("knowsAbout", merge_unique(person.get("knowsAbout"), KNOWS_ABOUT)),
        ("identifier", IDENTIFIERS),
    ):
        if person.get(key) != value:
            person[key] = value
            changed = True
    return changed


def indent_payload(doc) -> str:
    raw = json.dumps(doc, indent=2, ensure_ascii=False)
    return "\n".join("    " + line for line in raw.splitlines())


def _valid(payload: str) -> bool:
    try:
        json.loads(payload)
        return True
    except json.JSONDecodeError:
        return False


def process(name: str, check: bool) -> bool:
    """Return True when the file needed (or, in check mode, has) changes."""
    path = ROOT / name
    text = path.read_text(encoding="utf-8")
    needed = False

    # Enrich Person nodes in existing blocks, working backwards so offsets stay valid.
    for m in reversed(list(BLOCK.finditer(text))):
        try:
            doc = json.loads(m.group(2))
        except json.JSONDecodeError:
            continue  # audit.py reports invalid JSON; do not destroy it here
        people = [n for n in walk(doc) if n.get("@type") == "Person"]
        if not people:
            continue
        if any(enrich_person(p) for p in people):
            needed = True
            indent = m.group(1).split("\n")[-1] or "    "
            payload = indent_payload(doc).replace("\n    ", "\n" + indent)
            text = text[:m.start(2)] + payload + text[m.end(2):]

    # Pages that only *referenced* #person (or had no identity node at all) get
    # one canonical node, so the @id resolves with no network round trip.
    if not any(isinstance(n, dict) and n.get("@type") == "Person"
               for m in BLOCK.finditer(text)
               for n in walk(json.loads(m.group(2)) if _valid(m.group(2)) else {})):
        person = {
            "@type": "Person", "@id": PERSON_ID, "name": "Sai Karun Nandipati",
            "url": SITE,
            "jobTitle": ["Assistant Professor", "Project Manager"],
            "worksFor": [
                {"@type": "Organization",
                 "name": "P.B. Siddhartha College of Arts and Science"},
                {"@type": "Organization", "name": "Guiding Key Technologies"},
            ],
            "sameAs": list(SAME_AS), "identifier": IDENTIFIERS,
            "knowsAbout": list(KNOWS_ABOUT),
        }
        doc = {"@context": "https://schema.org", "@graph": [person]}
        block = (
            '    <script type="application/ld+json">\n'
            f'{indent_payload(doc)}\n'
            '    </script>\n'
        )
        assert "</head>" in text, name
        text = text.replace("</head>", block + "</head>", 1)
        needed = True

    if needed and not check:
        path.write_text(text, encoding="utf-8")
    return needed


def main() -> int:
    check = "--check" in sys.argv
    stale = [name for name in PAGES if process(name, check)]
    if check:
        if stale:
            print(f"{len(stale)} page(s) missing identity identifiers: {', '.join(stale)}")
            print("Run: python3 tools/enrich-identifiers.py")
            return 1
        print(f"identity identifiers up to date on {len(PAGES)} pages")
        return 0
    for name in stale:
        print("enriched", name)
    print(f"checked {len(PAGES)} pages; {len(stale)} updated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
