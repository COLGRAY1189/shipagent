"""Build the static ShipAgent site from data/tools.json into site/.

Standard library only. Pages: home (every shelf), one page per shelf, new this week, sponsor, about,
plus feed.xml, sitemap.xml, robots.txt and llms.txt so search engines and AI chatbots can read it.
"""
from __future__ import annotations

import datetime as dt
import html
import json
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
BASE = os.environ.get("SITE_URL", "https://colgray1189.github.io/shipagent/").rstrip("/") + "/"
REPO = "https://github.com/colgray1189/shipagent"
BRAND = "ShipAgent"

SHELVES = [
    # slug, name, one-line job, colour
    ("device", "Phone & emulator control", "Let your agent tap, swipe, screenshot and read logcat on a real phone or emulator.", "#2F5BD3"),
    ("code", "Kotlin code & architecture", "Skills that teach your agent clean Kotlin, Android architecture and Kotlin Multiplatform.", "#22707F"),
    ("ui", "Compose & UI", "Jetpack Compose and Material 3 know-how, UI audits and design checks.", "#7A4FB8"),
    ("testing", "Testing & debugging", "Agents that run UI tests, read crashes, lint Compose and check performance.", "#B23A48"),
    ("release", "Play Store & release", "Play Console, store listings, ASO and screenshots, driven from your agent.", "#1F8A5B"),
    ("build", "Gradle, build & dependencies", "Gradle builds, dependency lookups and upgrades without breaking the build.", "#8A5A2B"),
    ("money", "Ads, billing & analytics", "AdMob, Play Billing, RevenueCat and subscription set-up.", "#B07A0C"),
    ("docs", "Docs & library lookups", "Give your agent the real API of the libraries you use, not a guess.", "#5F6B2E"),
]
SHELF = {s[0]: s for s in SHELVES}
KIND_HELP = {
    "MCP server": "connects your agent to a tool",
    "Skill": "teaches your agent one job",
    "Plugin": "a bundle you install in one go",
    "Agent": "a ready-made agent",
    "Rules": "house rules for your agent",
}

e = html.escape


def fmt_stars(n: int) -> str:
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def fmt_date(iso: str) -> str:
    d = dt.date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%b %Y')}"


def row(t: dict, depth: str) -> str:
    s = SHELF[t["category"]]
    owner = t["repo"].split("/")[0]
    return f"""<li class="tool" style="--c:{s[3]}" data-text="{e((t['repo'] + ' ' + t['description'] + ' ' + t['kind']).lower())}">
  <a class="tool-link" href="{e(t['url'])}" rel="noopener">
    <span class="tool-name">{e(t['name'])}</span>
    <span class="tool-owner">by {e(owner)}</span>
  </a>
  <p class="tool-desc">{e(t['description'])}</p>
  <p class="tool-meta"><span class="kind" title="{e(KIND_HELP.get(t['kind'], ''))}">{e(t['kind'])}</span>
  <span class="stars" aria-label="{t['stars']} GitHub stars">&#9733; {fmt_stars(t['stars'])}</span>
  <span>updated {fmt_date(t['updated'])}</span></p>
</li>"""


def page(title: str, desc: str, path: str, body: str, depth: str, extra_head: str = "") -> str:
    canonical = BASE + path
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:type" content="website">
<link rel="alternate" type="application/rss+xml" title="{BRAND}: new tools" href="{depth}feed.xml">
<link rel="icon" href="{depth}icon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400&family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{depth}style.css">
{extra_head}
</head>
<body>
<a class="skip" href="#main">Skip to the list</a>
<header class="top">
  <a class="brand" href="{depth}"><svg aria-hidden="true" width="26" height="26" viewBox="0 0 32 32"><use href="{depth}icon.svg#mark"/></svg>{BRAND}</a>
  <nav aria-label="Site">
    <a href="{depth}new/">New this week</a>
    <a href="{REPO}/issues/new?template=suggest-a-tool.yml">Suggest a tool</a>
    <a href="{depth}sponsor/">Sponsor</a>
  </nav>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <p>{BRAND} lists open-source AI agent tools for people who build Android apps. Listings come from GitHub, are checked every morning, and are reviewed by hand.
  Curated with AI assistance. Not affiliated with Google, Anthropic or any tool listed.</p>
  <p><a href="{depth}about/">How tools get listed</a> <a href="{depth}feed.xml">RSS feed</a> <a href="{depth}llms.txt">llms.txt</a> <a href="{REPO}">Source on GitHub</a></p>
</footer>
<script src="{depth}app.js" defer></script>
</body>
</html>
"""


def shelf_tabs(counts: dict, depth: str, current: str = "") -> str:
    items = []
    for slug, name, _job, colour in SHELVES:
        cur = ' aria-current="page"' if slug == current else ""
        items.append(
            f'<li><a class="tab" style="--c:{colour}" href="{depth}shelf/{slug}/"{cur}>'
            f'<span class="tab-count">{counts.get(slug, 0)}</span><span class="tab-name">{e(name)}</span></a></li>'
        )
    return '<ul class="tabs">' + "".join(items) + "</ul>"


SEARCH = """<div class="search"><label for="q">Find a tool</label>
<input id="q" type="search" placeholder="Try adb, compose, play console, admob" autocomplete="off">
<p class="search-empty" hidden>Nothing matches that. Try a shorter word, or <a href="REPO/issues/new?template=suggest-a-tool.yml">suggest a tool</a>.</p></div>""".replace("REPO", REPO)


def item_list_ld(tools: list[dict], name: str) -> str:
    data = {
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": name,
        "numberOfItems": len(tools),
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": t["name"], "url": t["url"], "description": t["description"]}
            for i, t in enumerate(tools[:100], 1)
        ],
    }
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def write(rel: str, text: str) -> None:
    path = OUT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    data = json.loads((ROOT / "data" / "tools.json").read_text(encoding="utf-8"))
    launch = data.get("launch", "2026-12-03")
    cur = json.loads((ROOT / "data" / "curation.json").read_text(encoding="utf-8"))
    excluded = {r.lower() for r in cur.get("exclude", [])}
    tools = [t for t in data["tools"] if t["category"] in SHELF and t["repo"].lower() not in excluded]
    today = dt.date.fromisoformat(data["generated"])
    week_ago = (today - dt.timedelta(days=7)).isoformat()
    new = sorted((t for t in tools if t["first_seen"] > launch and t["first_seen"] >= week_ago),
                 key=lambda t: (t["first_seen"], t["stars"]), reverse=True)
    counts = {s: sum(t["category"] == s for t in tools) for s in SHELF}
    by_shelf = {s: [t for t in tools if t["category"] == s] for s in SHELF}

    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "assets", OUT)

    # Home
    sections = []
    for slug, name, job, colour in SHELVES:
        top = by_shelf[slug][:8]
        more = len(by_shelf[slug]) - len(top)
        more_link = f'<a class="more" href="shelf/{slug}/">See all {len(by_shelf[slug])} {e(name.lower())} tools</a>' if more > 0 else ""
        sections.append(f"""<section class="shelf" id="{slug}" style="--c:{colour}">
  <h2><a href="shelf/{slug}/">{e(name)}</a></h2>
  <p class="job">{e(job)}</p>
  <ol class="tools">{''.join(row(t, '') for t in top)}</ol>
  {more_link}
</section>""")
    new_note = (f'<p class="fresh"><a href="new/">{len(new)} added this week</a></p>' if new else "")
    home = f"""<section class="hero">
  <h1>AI agent tools for building Android apps</h1>
  <p class="lede">{len(tools)} skills, MCP servers and plugins for Claude Code, Codex, Cursor and Gemini, sorted by the job they do for you. Checked against GitHub every morning.</p>
  {new_note}
  {shelf_tabs(counts, '')}
</section>
{SEARCH}
<div class="shelves">{''.join(sections)}</div>"""
    write("index.html", page(f"{BRAND}: AI agent tools for Android developers (skills, MCP servers, plugins)",
                             f"{len(tools)} AI agent skills, MCP servers and plugins for Android app development, sorted by job: "
                             "device control, Compose, testing, Play Store, Gradle, AdMob and billing. Updated daily.",
                             "", home, "", item_list_ld(tools, "AI agent tools for Android developers")))

    # Shelf pages
    for slug, name, job, colour in SHELVES:
        lst = by_shelf[slug]
        body = f"""<section class="hero hero-shelf" style="--c:{colour}">
  <p class="crumb"><a href="../../">All shelves</a></p>
  <h1>{e(name)} tools for AI agents</h1>
  <p class="lede">{e(job)} {len(lst)} open-source tools, most-starred first.</p>
  {shelf_tabs(counts, '../../', slug)}
</section>
{SEARCH}
<section class="shelf" style="--c:{colour}"><ol class="tools">{''.join(row(t, '../../') for t in lst)}</ol></section>"""
        write(f"shelf/{slug}/index.html", page(
            f"{name} tools for AI agents on Android | {BRAND}",
            f"{len(lst)} AI agent skills and MCP servers for Android: {job}",
            f"shelf/{slug}/", body, "../../", item_list_ld(lst, f"{name} tools for Android AI agents")))

    # New this week
    if new:
        new_body = f'<section class="shelf" style="--c:var(--ink)"><ol class="tools">{"".join(row(t, "../") for t in new)}</ol></section>'
    else:
        new_body = ('<p class="empty">No new tools yet this week. The list is checked every morning; '
                    f'<a href="{REPO}/issues/new?template=suggest-a-tool.yml">suggest one</a> if you know a good one.</p>')
    write("new/index.html", page(f"New AI agent tools for Android this week | {BRAND}",
                                 "Android AI agent skills and MCP servers added to ShipAgent in the last seven days.",
                                 "new/", f'<section class="hero"><h1>New this week</h1><p class="lede">Tools added in the last seven days.</p></section>{new_body}', "../"))

    # Sponsor
    sponsor = f"""<section class="hero"><h1>Sponsor {BRAND}</h1>
<p class="lede">Put your tool in front of Android developers who are choosing what to give their AI agent next.</p></section>
<section class="prose">
<h2>What a sponsor gets</h2>
<p>One sponsor at a time, for a week: a short line with your name, a 40-character pitch and a link at the top of every shelf page and in the weekly roundup.
Sponsor slots are marked as sponsored and sit apart from the free listings, which stay ranked by GitHub stars.</p>
<h2>Ask about a slot</h2>
<p><a class="button" href="{REPO}/issues/new?template=sponsor.yml">Ask about sponsoring</a></p>
<p class="small">{BRAND} is curated with AI assistance and checked by hand before anything goes live. We only take sponsors whose product is useful to Android developers.</p>
</section>"""
    write("sponsor/index.html", page(f"Sponsor {BRAND}", "Reach Android developers who use AI coding agents.", "sponsor/", sponsor, "../"))

    about = f"""<section class="hero"><h1>How tools get listed</h1></section>
<section class="prose">
<p>Every morning a script searches GitHub for skills, MCP servers, plugins and agent rules that help build Android apps. A tool is listed when:</p>
<ul>
<li>its name or description is about Android work (Kotlin, Compose, adb, Gradle, Play Console, AdMob and the like),</li>
<li>it is for an AI agent (Claude Code, Codex, Cursor, Gemini, Copilot or any MCP client),</li>
<li>it has at least 3 GitHub stars and was updated in the last year.</li>
</ul>
<p>Then a person reads the list. End-user apps, reverse-engineering kits and anything off-topic come off.
Tools are sorted by GitHub stars inside each shelf, and sponsors never change that order.</p>
<p>Know a tool that belongs here? <a href="{REPO}/issues/new?template=suggest-a-tool.yml">Suggest it</a>.</p>
</section>"""
    write("about/index.html", page(f"How tools get listed | {BRAND}", "How ShipAgent finds and checks Android AI agent tools.", "about/", about, "../"))

    # Feed, sitemap, robots, llms.txt
    feed_items = sorted(tools, key=lambda t: (t["first_seen"], t["stars"]), reverse=True)[:40]
    rss = "".join(
        f"<item><title>{e(t['name'])} ({e(SHELF[t['category']][1])})</title><link>{e(t['url'])}</link>"
        f"<guid isPermaLink=\"false\">{e(t['repo'])}</guid><description>{e(t['description'])}</description>"
        f"<pubDate>{dt.datetime.fromisoformat(t['first_seen']).strftime('%a, %d %b %Y 06:00:00 +0000')}</pubDate></item>"
        for t in feed_items)
    write("feed.xml", f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{BRAND}: new AI agent tools for Android</title>'
          f"<link>{BASE}</link><description>New skills, MCP servers and plugins for Android development.</description>{rss}</channel></rss>\n")
    urls = ["", "new/", "sponsor/", "about/"] + [f"shelf/{s}/" for s in SHELF]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
          + "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{today.isoformat()}</lastmod></url>" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    lines = [f"# {BRAND}", "", f"> {len(tools)} open-source AI agent tools (skills, MCP servers, plugins) for Android app development, "
             "sorted by job. Updated daily from GitHub and reviewed by hand.", ""]
    for slug, name, job, _ in SHELVES:
        lines += [f"## {name}", job, ""]
        lines += [f"- [{t['name']}]({t['url']}): {t['description']} ({t['kind']}, {t['stars']} stars)" for t in by_shelf[slug]]
        lines.append("")
    write("llms.txt", "\n".join(lines))
    write(".nojekyll", "")
    print(f"built {len(tools)} tools, {len(new)} new this week, into {OUT}")


if __name__ == "__main__":
    main()
