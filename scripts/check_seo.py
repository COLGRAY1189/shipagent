"""SEO check over site/: title and description length, duplicates, one h1, canonical, og:image, valid JSON-LD.

Exit 1 when any page breaks a rule. Limits follow common search-result truncation: titles up to 60 characters,
descriptions 70-160 characters.
"""
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
problems = []
titles, descs = Counter(), Counter()
pages = [p for p in SITE.rglob("*.html") if p.name != "404.html"]
for p in pages:
    rel = p.relative_to(SITE).as_posix()
    t = p.read_text(encoding="utf-8")
    title = html.unescape((re.search(r"<title>(.*?)</title>", t) or [None, ""])[1])
    desc = html.unescape((re.search(r'<meta name="description" content="(.*?)">', t) or [None, ""])[1])
    titles[title] += 1
    descs[desc] += 1
    if not 15 <= len(title) <= 60:
        problems.append(f"{rel}: title {len(title)} chars: {title}")
    if not 70 <= len(desc) <= 160:
        problems.append(f"{rel}: description {len(desc)} chars")
    if len(re.findall(r"<h1[ >]", t)) != 1:
        problems.append(f"{rel}: {len(re.findall(r'<h1[ >]', t))} h1 tags")
    for tag in ('rel="canonical"', 'property="og:image"'):
        if tag not in t:
            problems.append(f"{rel}: missing {tag}")
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S):
        try:
            json.loads(block)
        except ValueError as err:
            problems.append(f"{rel}: bad JSON-LD ({err})")
problems += [f"duplicate title x{n}: {k}" for k, n in titles.items() if n > 1]
problems += [f"duplicate description x{n}: {k[:60]}" for k, n in descs.items() if n > 1]
print(f"checked {len(pages)} pages, {len(problems)} problems")
for line in problems[:25]:
    print("  ", line)
sys.exit(1 if problems else 0)
