"""Build the static ShipAgent site (design B) from data/ into site/.

Standard library only. Pages: home, browse, one per job (shelf), one per tool, guides, new, sponsor, about, 404,
plus feed.xml, sitemap.xml, robots.txt and llms.txt so search engines and AI chatbots can read it.
"""
from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from guides import GUIDES  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site"
BASE = os.environ.get("SITE_URL", "https://colgray1189.github.io/shipagent/").rstrip("/") + "/"
REPO = "https://github.com/colgray1189/shipagent"
SUGGEST = f"{REPO}/issues/new?template=suggest-a-tool.yml"
SPONSOR_FORM = f"{REPO}/issues/new?template=sponsor.yml"
BRAND = "ShipAgent"
SITE_CFG = json.loads((ROOT / "data" / "site.json").read_text(encoding="utf-8"))
BEACON = SITE_CFG.get("cf_beacon_token", "")
GOOGLE_VERIFY = SITE_CFG.get("google_site_verification", "")
e = html.escape

SHELVES = [
    ("device", "Phone & emulator control", "Let your agent tap, swipe, screenshot and read logcat on a real phone or emulator.",
     "M7 2h10a2 2 0 012 2v16a2 2 0 01-2 2H7a2 2 0 01-2-2V4a2 2 0 012-2zM11 18h2"),
    ("code", "Kotlin & architecture", "Skills that teach your agent clean Kotlin, Android architecture and Kotlin Multiplatform.",
     "M8 6l-5 6 5 6M16 6l5 6-5 6"),
    ("ui", "Compose & UI", "Jetpack Compose and Material 3 know-how, UI audits and design checks.",
     "M5 3h14a2 2 0 012 2v14a2 2 0 01-2 2H5a2 2 0 01-2-2V5a2 2 0 012-2zM3 9h18M9 21V9"),
    ("testing", "Testing & debugging", "Agents that run UI tests, read crashes, lint Compose and check performance.",
     "M12 3a9 9 0 110 18 9 9 0 010-18zM8.5 12l2.5 2.5 4.5-5"),
    ("release", "Play Store & release", "Play Console, store listings, ASO and screenshots, driven from your agent.",
     "M12 16V4M7 9l5-5 5 5M5 20h14"),
    ("build", "Gradle & dependencies", "Gradle builds, dependency lookups and upgrades without breaking the build.",
     "M21 16V8l-9-5-9 5v8l9 5 9-5zM3.3 7L12 12l8.7-5M12 22V12"),
    ("money", "Ads, billing & analytics", "AdMob, Play Billing, RevenueCat and subscription set-up.",
     "M12 3a9 9 0 110 18 9 9 0 010-18zM14.5 9.5c-.5-1-1.5-1.5-2.5-1.5-1.4 0-2.5.8-2.5 2s1.1 1.7 2.5 2 2.5.8 2.5 2-1.1 2-2.5 2c-1 0-2-.5-2.5-1.5M12 6.5V8M12 16v1.5"),
    ("docs", "Docs & library lookups", "Give your agent the real API of the libraries you use, not a guess.",
     "M4 19.5A2.5 2.5 0 016.5 17H20V3H6.5A2.5 2.5 0 004 5.5v14zM4 19.5A2.5 2.5 0 006.5 22H20v-5"),
]
SHELF = {s[0]: s for s in SHELVES}
KIND_HELP = {
    "MCP server": "Connects your agent to a tool or device through the Model Context Protocol.",
    "Skill": "A folder of instructions that teaches your agent one job.",
    "Plugin": "A bundle of skills, commands or servers you install in one go.",
    "Agent": "A ready-made agent set up for this job.",
    "Rules": "House rules your agent follows in this project.",
}
SEARCH_ICON = "M11 4a7 7 0 110 14 7 7 0 010-14zM20 20l-3.5-3.5"
ARROW = "M5 12h14M12 5l7 7-7 7"

FEATURE = """<div class="feat" aria-hidden="true">
  <div class="feat-log">
    <div class="ask"><span class="ask-t"></span><span class="caret"></span></div>
    <div class="using">using <b class="tool-n"></b></div>
    <div class="step"><i></i><span></span></div>
    <div class="step"><i></i><span></span></div>
    <div class="step"><i></i><span></span></div>
    <div class="shot"><div></div><div></div><div></div><b></b></div>
  </div>
  <div class="phone"><div class="scr">
    <div class="bar"><span>9:41</span><span>5G</span></div>
    <div class="view" data-v="0"><div class="ttl">Sign in</div><div class="fld">Email</div><div class="fld">Password</div>
      <div class="btn">Sign in<span class="ripple"></span></div><div class="lnk">Forgot password?</div><div class="or">or</div>
      <div class="alt">Continue with email link</div><div class="alt">Create an account</div></div>
    <div class="view" data-v="1"><div class="ttl">Releases</div>
      <div class="mcard"><small>Internal testing</small><b>Build 42</b><br><span class="pill" data-p>Uploading</span></div>
      <div class="mcard"><small>Production</small><b>Build 41</b><br><span class="pill ok">Live</span></div>
      <div class="mcard"><small>Closed testing</small><b>Build 40</b><br><span class="pill">Archived</span></div>
      <div class="mcard"><small>Crash-free users</small><b>99.6%</b></div></div>
    <div class="view" data-v="2"><div class="ttl">Checkout test</div>
      <div class="trow">Open cart<span class="dot"></span></div><div class="trow">Add item<span class="dot"></span></div>
      <div class="trow">Pay with test card<span class="dot"></span></div><div class="trow">See receipt<span class="dot"></span></div>
      <div class="mcard" style="margin-top:12px"><small>Device</small><b>Pixel 8 emulator</b></div><div class="mcard"><small>Last run</small><b>Just now</b></div></div>
    <div class="view" data-v="3"><div class="ttl">Ad units</div>
      <div class="mcard"><small>New rewarded unit</small><b>Level end reward</b><br><span class="pill" data-p>Creating</span></div>
      <div class="mcard"><small>Impressions this week</small><div class="bars"><span style="height:40%"></span><span style="height:65%"></span><span style="height:52%"></span><span style="height:80%"></span><span style="height:70%"></span><span style="height:95%"></span></div></div></div>
    <div class="pnav"><span class="on"></span><span></span><span></span><span></span></div><div class="flash"></div>
  </div></div>
  <div class="dots-nav"><span></span><span></span><span></span><span></span></div>
</div>"""


def icon(path: str, size: int = 18) -> str:
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{path}"/></svg>')


def stars(n: int) -> str:
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def nice_date(iso: str) -> str:
    d = dt.date.fromisoformat(iso)
    return f"{d.day} {d.strftime('%b %Y')}"


def slug_of(t: dict) -> str:
    own, name = t["repo"].lower().split("/", 1)
    clean = lambda s: re.sub(r"[^a-z0-9]+", "-", s).strip("-")  # noqa: E731
    return f"{clean(own)}--{clean(name)}"


def owner(t: dict) -> str:
    return t["repo"].split("/")[0]


def avatar(t: dict, size: int = 40) -> str:
    return (f'<img class="av" src="https://avatars.githubusercontent.com/{e(owner(t))}?s={size * 2}" width="{size}" '
            f'height="{size}" alt="" loading="lazy" decoding="async">')


# ---------- building blocks ----------

def header(depth: str, current: str = "") -> str:
    def nav(href: str, label: str, key: str) -> str:
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{depth}{href}"{cur}>{label}</a>'
    return f"""<a class="skip" href="#main">Skip to content</a>
<div class="wrap hd"><a class="logo" href="{depth}"><span><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{ARROW}"/></svg></span>{BRAND}</a>
<nav aria-label="Site">{nav('browse/', 'Browse', 'browse')}{nav('guides/', 'Guides', 'guides')}{nav('new/', 'New this week', 'new')}{nav('sponsor/', 'Sponsor', 'sponsor')}</nav>
<a class="cta" href="{SUGGEST}">Submit a tool</a></div>"""


def footer(depth: str) -> str:
    return f"""<footer class="foot"><div class="wrap cols"><div><a class="logo" href="{depth}" style="color:var(--ink)"><span><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{ARROW}"/></svg></span>{BRAND}</a>
<p>Open-source AI agent tools for building Android apps, checked against GitHub every morning and reviewed by hand. Curated with AI assistance. Not affiliated with Google, Anthropic or any tool listed.</p></div>
<nav aria-label="Footer"><a href="{depth}browse/">All tools</a><a href="{depth}guides/">Guides</a><a href="{depth}about/">How tools get listed</a><a href="{depth}sponsor/">Sponsor</a><a href="{depth}feed.xml">RSS</a><a href="{depth}llms.txt">llms.txt</a><a href="{REPO}">GitHub</a></nav></div></footer>"""


def ld_json(data: dict) -> str:
    """JSON for a <script> block. Tool names and descriptions come from anyone's GitHub repo, so <, > and & are
    written as \\u escapes: a description holding "</script>" can then never end the block and run its own code."""
    return (json.dumps(data, ensure_ascii=False)
            .replace("&", "\\u0026").replace("<", "\\u003c").replace(">", "\\u003e"))


def fit_title(title: str) -> str:
    """Keep titles inside the ~60 characters search results show: drop the brand first, then cut at a word."""
    if len(title) > 60 and title.endswith(f" | {BRAND}"):
        title = title[: -len(f" | {BRAND}")]
    if len(title) > 60:
        title = title[:59].rsplit(" ", 1)[0].rstrip(":,(-") + "…"
    return title


def fit_desc(desc: str) -> str:
    """Descriptions of 70-160 characters: pad short ones with what the site is, cut long ones at a word."""
    desc = " ".join(desc.split())
    if len(desc) < 70:
        desc = f"{desc.rstrip('.')}. Listed on {BRAND}, the directory of AI agent tools for Android development."
    if len(desc) > 160:
        desc = desc[:159].rsplit(" ", 1)[0].rstrip(".,;:(-") + "…"
    return desc


def page(title: str, desc: str, path: str, band: str, body: str, depth: str, ld: list | None = None,
         feature: bool = False, og_type: str = "website") -> str:
    title, desc = fit_title(title), fit_desc(desc)
    canonical = BASE + path
    verify = f'\n<meta name="google-site-verification" content="{e(GOOGLE_VERIFY)}">' if GOOGLE_VERIFY else ""
    lds = "".join(f'<script type="application/ld+json">{ld_json(x)}</script>' for x in (ld or []))
    feature_js = f'<script src="{depth}feature.js" defer></script>' if feature else ""
    if BEACON:  # Cloudflare Web Analytics: no cookies, counts visits for the daily traffic report
        feature_js += ("<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
                       f"data-cf-beacon='{{\"token\": \"{e(BEACON)}\"}}'></script><!-- End Cloudflare Web Analytics -->")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:type" content="{og_type}">
<meta property="og:image" content="{BASE}og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{BRAND}: give your AI agent the right tools for Android">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}og.png">
<meta name="theme-color" content="#0D1F1B">{verify}
<link rel="alternate" type="application/rss+xml" title="{BRAND}: new tools" href="{depth}feed.xml">
<link rel="icon" href="{depth}icon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Geist+Mono:wght@500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{depth}style.css">
{lds}
</head>
<body>
<div class="band">{band}</div>
<main id="main" class="wrap">
{body}
</main>
{footer(depth)}
<script src="{depth}app.js" defer></script>
{feature_js}
</body>
</html>
"""


def row(t: dict, depth: str) -> str:
    text = e(f"{t['repo']} {t['description']} {t['kind']} {SHELF[t['category']][1]} {' '.join(t.get('topics', []))}".lower())
    seen = t["first_seen"].replace("-", "")
    return f"""<li class="row" data-text="{text}" data-stars="{t['stars']}" data-new="{seen}"><a href="{depth}tool/{slug_of(t)}/">{avatar(t)}
<div><div class="nm">{e(t['name'])}<small>{e(owner(t))}</small></div><div class="ds">{e(t['description'])}</div></div>
<div class="mt"><span class="badge">{e(t['kind'])}</span><span class="num" aria-label="{t['stars']} GitHub stars">&#9733; {stars(t['stars'])}</span></div></a></li>"""


def card(t: dict, depth: str) -> str:
    return f"""<a class="tc" href="{depth}tool/{slug_of(t)}/"><div class="h">{avatar(t)}<div><div class="nm">{e(t['name'])}</div><div class="ow">{e(owner(t))}</div></div></div>
<div class="ds">{e(t['description'])}</div><div class="ft"><span class="badge">{e(t['kind'])}</span><span class="num">&#9733; {stars(t['stars'])}</span><span>{e(SHELF[t['category']][1])}</span></div></a>"""


def sponsor_slot(sponsor: dict | None, depth: str) -> str:
    if sponsor:
        return (f'<div class="sp"><span class="tag">Sponsored</span><span><b>{e(sponsor["name"])}</b>: {e(sponsor["pitch"])}</span>'
                f'<a class="go" href="{e(sponsor["url"])}" rel="sponsored noopener">Visit</a></div>')
    return (f'<div class="sp"><span class="tag">Sponsored</span><span>Your Android dev tool here, in front of developers choosing '
            f'what to give their agent next.</span><a class="go" href="{depth}sponsor/">Sponsor this spot</a></div>')


def list_block(tools: list[dict], depth: str, sponsor: dict | None, placeholder: str) -> str:
    return f"""<div class="list-tools"><label class="filter">{icon(SEARCH_ICON)}<span class="skip">Filter</span><input id="q" type="search" placeholder="{e(placeholder)}" autocomplete="off"></label>
<div class="seg" role="group" aria-label="Sort"><button type="button" data-sort="stars" aria-pressed="true">Most starred</button><button type="button" data-sort="new" aria-pressed="false">Newest</button></div></div>
{sponsor_slot(sponsor, depth)}
<ol class="rows">{''.join(row(t, depth) for t in tools)}</ol>
<p class="empty" data-filter hidden>Nothing matches that. Try a shorter word, or <a href="{SUGGEST}" style="color:var(--accent-ink);text-decoration:underline">suggest a tool</a>.</p>"""


def side(counts: dict, depth: str, current: str, kinds: dict) -> str:
    jobs = "".join(
        f'<a href="{depth}shelf/{s}/"{" aria-current=page" if s == current else ""}>{icon(p)}{e(n)}<em class="num">{counts[s]}</em></a>'
        for s, n, _j, p in SHELVES)
    all_cur = " aria-current=page" if current == "all" else ""
    return f"""<aside class="side"><div class="grp"><h4>Jobs</h4><a href="{depth}browse/"{all_cur}>{icon(SEARCH_ICON)}All tools<em class="num">{sum(counts.values())}</em></a>{jobs}</div></aside>"""


def band_head(depth: str, current: str, crumb: str, h1: str, sub: str, extra: str = "") -> str:
    return f"""{header(depth, current)}<div class="wrap page-head">{crumb}<h1>{h1}</h1><p class="sub">{sub}</p>{extra}</div>"""


def crumbs(depth: str, items: list[tuple[str, str]]) -> str:
    parts = [f'<a href="{depth}">Home</a>'] + [f'<a href="{depth}{href}">{e(label)}</a>' if href else e(label) for label, href in items]
    return '<p class="crumb">' + " / ".join(parts) + "</p>"


def breadcrumb_ld(items: list[tuple[str, str]]) -> dict:
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": name, "item": BASE + href} for i, (name, href) in enumerate(items, 1)]}


def item_list_ld(tools: list[dict], name: str) -> dict:
    return {"@context": "https://schema.org", "@type": "ItemList", "name": name, "numberOfItems": len(tools),
            "itemListElement": [{"@type": "ListItem", "position": i, "url": f"{BASE}tool/{slug_of(t)}/", "name": t["name"]}
                                for i, t in enumerate(tools[:100], 1)]}


def faq_ld(pairs: list[tuple[str, str]]) -> dict:
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pairs]}


def faq_html(pairs: list[tuple[str, str]]) -> str:
    return '<div class="faq">' + "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in pairs) + "</div>"


def write(rel: str, text: str) -> None:
    path = OUT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


HOME_FAQ = [
    ("What is ShipAgent?",
     "A free directory of open-source AI agent tools (skills, MCP servers and plugins) for people who build Android apps, sorted by the job each tool does."),
    ("What is an MCP server?",
     "A small program that connects an AI agent to a tool through the Model Context Protocol. An Android MCP server lets an agent use adb, an emulator, Gradle or Play Console."),
    ("What is an agent skill?",
     "A folder of instructions, usually a SKILL.md file with optional scripts, that teaches an agent one job, such as writing Jetpack Compose the current way."),
    ("Which AI agents do these tools work with?",
     "Most work with Claude Code, and many also with Codex, Cursor, Gemini CLI, GitHub Copilot or any MCP client. Each tool's page links to its README with setup steps."),
    ("How are tools chosen?",
     "A script searches GitHub every morning for Android agent tools with at least 3 stars, updated in the last year. A person then reviews the list and removes anything off-topic."),
    ("Can I add my tool?",
     "Yes. Use Submit a tool; listings are free and ranked by GitHub stars. Sponsors never change that order."),
]


def main() -> None:
    data = json.loads((ROOT / "data" / "tools.json").read_text(encoding="utf-8"))
    cur = json.loads((ROOT / "data" / "curation.json").read_text(encoding="utf-8"))
    excluded = {r.lower() for r in cur.get("exclude", [])}
    sp_file = ROOT / "data" / "sponsor.json"
    launch = data.get("launch", data["generated"])
    today = dt.date.fromisoformat(data["generated"])
    sponsor = None
    if sp_file.exists():
        sp = json.loads(sp_file.read_text(encoding="utf-8"))
        # Only plain https links: a javascript: or data: link would run code when a visitor clicks Visit.
        if sp.get("start", "") <= today.isoformat() <= sp.get("end", "") and str(sp.get("url", "")).startswith("https://"):
            sponsor = sp
    tools = [t for t in data["tools"] if t["category"] in SHELF and t["repo"].lower() not in excluded]
    tools.sort(key=lambda t: (-t["stars"], t["repo"].lower()))
    week_ago = (today - dt.timedelta(days=7)).isoformat()
    new = sorted((t for t in tools if t["first_seen"] > launch and t["first_seen"] >= week_ago),
                 key=lambda t: (t["first_seen"], t["stars"]), reverse=True)
    counts = {s: sum(t["category"] == s for t in tools) for s in SHELF}
    by_shelf = {s: [t for t in tools if t["category"] == s] for s in SHELF}
    kinds: dict[str, int] = {}
    for t in tools:
        kinds[t["kind"]] = kinds.get(t["kind"], 0) + 1
    guides = [dict(g, tools=[t for t in tools if g["match"](t)]) for g in GUIDES]
    guides = [g for g in guides if g["tools"]]
    upd = f'<b class="live" data-updated="{today.isoformat()}">{nice_date(today.isoformat())}</b>'

    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "assets", OUT)

    # ---- Home
    band = f"""{header('', '')}<section class="wrap hero"><div><h1>Give your AI agent the right tools for Android</h1>
<p class="sub">{len(tools)} skills, MCP servers and plugins for Claude Code, Codex, Cursor and Gemini, sorted by the job they do. Reviewed by hand, refreshed every morning.</p>
<form class="search" action="browse/" role="search">{icon(SEARCH_ICON)}<label class="skip" for="hq">Search tools</label><input id="hq" name="q" type="search" placeholder="Try adb, compose, play console"><button type="submit">Search</button></form>
<div class="trust"><span><b class="num">{len(tools)}</b> tools</span><span><b>8</b> jobs</span><span>Updated {upd}</span></div></div>
{FEATURE}</section>"""
    jobs = ""
    for slug, name, _job, path in SHELVES:
        best = by_shelf[slug][0]
        jobs += f"""<a class="job" href="shelf/{slug}/"><span class="ic">{icon(path, 19)}</span><div><h3>{e(name)}</h3><span class="n">{counts[slug]} tools</span></div>
<div class="top">{avatar(best, 28)}<div><b>{e(best['name'])}</b><small>Most starred, &#9733; {stars(best['stars'])}</small></div></div></a>"""
    guide_cards = "".join(
        f'<a class="guide" href="guides/{g["slug"]}/"><span class="ic">{icon("M4 19.5A2.5 2.5 0 016.5 17H20V3H6.5A2.5 2.5 0 004 5.5v14z", 19)}</span>'
        f'<div><h3>{e(g["title"])}</h3><p>{e(g["short"])}</p></div></a>' for g in guides[:4])
    new_sec = ""
    if new:
        new_sec = f"""<section class="sec"><div class="sec-h"><div><h2>New this week</h2><p class="l">Added in the last seven days.</p></div><a href="new/">See all new</a></div>
<div class="grid">{''.join(card(t, '') for t in new[:6])}</div></section>"""
    body = f"""<section class="sec"><div class="sec-h"><div><h2>Browse by job</h2><p class="l">Pick what you want your agent to do.</p></div><a href="browse/">All {len(tools)} tools</a></div><div class="jobs">{jobs}</div></section>
<section class="sec"><div class="sec-h"><div><h2>Most starred</h2><p class="l">The tools Android developers rely on most.</p></div><a href="browse/">Browse all</a></div><div class="grid">{''.join(card(t, '') for t in tools[:9])}</div></section>
{new_sec}
<section class="sec"><div class="sec-h"><div><h2>Guides</h2><p class="l">Straight answers to what Android developers ask about AI agents.</p></div><a href="guides/">All guides</a></div><div class="guides">{guide_cards}</div></section>
<section class="sec">{sponsor_slot(sponsor, '')}</section>
<section class="sec"><div class="sec-h"><div><h2>Questions</h2></div></div>{faq_html(HOME_FAQ)}</section>"""
    site_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": BRAND, "url": BASE,
               "potentialAction": {"@type": "SearchAction", "target": BASE + "browse/?q={search_term_string}",
                                   "query-input": "required name=search_term_string"}}
    write("index.html", page(f"{BRAND}: Android MCP servers and agent skills",
                             f"{len(tools)} Android MCP servers, agent skills and plugins for Claude Code, Codex and Cursor, "
                             "sorted by job: phone control, Compose, testing and Play Console.",
                             "", band, body, "", [site_ld, item_list_ld(tools, "AI agent tools for Android developers"), faq_ld(HOME_FAQ)],
                             feature=True))

    # ---- Browse (all tools)
    band = band_head("../", "browse", crumbs("../", [("All tools", "")]), "All AI agent tools for Android",
                     f"Every listed skill, MCP server and plugin, {len(tools)} in all. Filter by name or job, or sort by newest.")
    body = f'<div class="layout">{side(counts, "../", "all", kinds)}<div>{list_block(tools, "../", sponsor, "Filter all tools: adb, compose, gradle")}</div></div>'
    write("browse/index.html", page(f"All {len(tools)} AI agent tools for Android development | {BRAND}",
                                    "Browse every AI agent skill, MCP server and plugin for Android development, ranked by GitHub stars.",
                                    "browse/", band, body, "../", [item_list_ld(tools, "All Android AI agent tools")]))

    # ---- Shelves
    for slug, name, job, path in SHELVES:
        lst = by_shelf[slug]
        band = band_head("../../", "browse", crumbs("../../", [("All tools", "browse/"), (name, "")]),
                         f"{e(name)} tools for AI agents", f"{e(job)} {len(lst)} open-source tools, most-starred first.")
        body = f'<div class="layout">{side(counts, "../../", slug, kinds)}<div>{list_block(lst, "../../", sponsor, "Filter " + name.lower() + " tools")}</div></div>'
        write(f"shelf/{slug}/index.html", page(
            f"{name} tools for Android AI agents | {BRAND}",
            f"{len(lst)} Android MCP servers and agent skills. {job}",
            f"shelf/{slug}/", band, body, "../../",
            [item_list_ld(lst, f"{name} tools for Android AI agents"), breadcrumb_ld([("Home", ""), ("All tools", "browse/"), (name, f"shelf/{slug}/")])]))

    # ---- Tool pages (repos with the same name get their owner in the title)
    same_name: dict[str, int] = {}
    for t in tools:
        same_name[t["name"].lower()] = same_name.get(t["name"].lower(), 0) + 1
    for t in tools:
        s = SHELF[t["category"]]
        similar = [x for x in by_shelf[t["category"]] if x is not t][:6]
        in_guides = [g for g in guides if t in g["tools"]]
        extra = f"""<div class="actions"><a class="btn-main" href="{e(t['url'])}" rel="noopener">View on GitHub {icon(ARROW, 16)}</a>
<a class="btn-ghost" href="../../shelf/{s[0]}/">More {e(s[1].lower())} tools</a></div>"""
        band = f"""{header('../../', 'browse')}<div class="wrap page-head">{crumbs('../../', [(s[1], f'shelf/{s[0]}/'), (t['name'], '')])}
<div class="tool-head">{avatar(t, 64)}<div><h1 style="margin:0">{e(t['name'])}</h1><span class="ow">by {e(owner(t))}</span></div></div>
<p class="sub">{e(t['description'])}</p>{extra}</div>"""
        facts = f"""<div class="facts"><div><small>Type</small><b>{e(t['kind'])}</b></div><div><small>GitHub stars</small><b class="num">{t['stars']:,}</b></div>
<div><small>Last updated</small><b>{nice_date(t['updated'])}</b></div><div><small>Licence</small><b>{e(t['license'] or 'Not stated')}</b></div></div>"""
        guide_links = ("<h2>Featured in</h2><ul>" + "".join(f'<li><a href="../../guides/{g["slug"]}/">{e(g["title"])}</a></li>' for g in in_guides) + "</ul>") if in_guides else ""
        topics = (f"<p>Topics on GitHub: {e(', '.join(t['topics']))}.</p>" if t.get("topics") else "")
        lang = f" It is written mainly in {e(t['language'])}." if t.get("language") else ""
        body = f"""<section class="sec">{facts}</section>
<section class="sec prose"><h2>What it does</h2><p>{e(t['description'])}</p>
<p>{e(t['name'])} is {'an' if t['kind'] in ('MCP server', 'Agent') else 'a'} {e(t['kind'] if t['kind'] == 'MCP server' else t['kind'].lower())} listed under <a href="../../shelf/{s[0]}/">{e(s[1])}</a>. {e(KIND_HELP.get(t['kind'], ''))}{lang}</p>
{topics}<h2>How to set it up</h2><p>Setup steps differ between tools and agents. Follow the README on <a href="{e(t['url'])}" rel="noopener">GitHub</a>, which lists the agents it supports and the install command.</p>
{guide_links}</section>
<section class="sec"><div class="sec-h"><div><h2>Similar tools</h2><p class="l">More {e(s[1].lower())} tools, most-starred first.</p></div><a href="../../shelf/{s[0]}/">See all {counts[s[0]]}</a></div>
<div class="grid">{''.join(card(x, '../../') for x in similar)}</div></section>"""
        ld = {"@context": "https://schema.org", "@type": "SoftwareSourceCode", "name": t["name"], "description": t["description"],
              "codeRepository": t["url"], "author": {"@type": "Person", "name": owner(t)},
              "dateModified": t["updated"], "programmingLanguage": t.get("language") or None, "license": t.get("license") or None}
        ld = {k: v for k, v in ld.items() if v is not None}
        write(f"tool/{slug_of(t)}/index.html", page(
            (f"{t['name']} by {owner(t)}: Android {t['kind']}" if same_name[t["name"].lower()] > 1
             else f"{t['name']}: Android {t['kind']} for AI agents | {BRAND}"),
            f"{t['name']} by {owner(t)}: {t['description']}",
            f"tool/{slug_of(t)}/", band, body, "../../",
            [ld, breadcrumb_ld([("Home", ""), (s[1], f"shelf/{s[0]}/"), (t["name"], f"tool/{slug_of(t)}/")])], og_type="article"))

    # ---- Guides
    band = band_head("../", "guides", crumbs("../", [("Guides", "")]), "Guides",
                     "Short answers to what Android developers ask about AI agents, each with the tools that do the job.")
    cards = "".join(f'<a class="guide" href="{g["slug"]}/"><span class="ic">{icon("M4 19.5A2.5 2.5 0 016.5 17H20V3H6.5A2.5 2.5 0 004 5.5v14z", 19)}</span>'
                    f'<div><h3>{e(g["title"])}</h3><p>{e(g["short"])} {len(g["tools"])} tools.</p></div></a>' for g in guides)
    write("guides/index.html", page(f"Guides: AI agents for Android development | {BRAND}",
                                    "Guides to AI agent tools for Android: phone control, Play Console, Compose, testing, AdMob, Gradle and KMP.",
                                    "guides/", band, f'<section class="sec"><div class="guides">{cards}</div></section>', "../"))
    for g in guides:
        lst = g["tools"]
        band = band_head("../../", "guides", crumbs("../../", [("Guides", "guides/"), (g["title"], "")]), e(g["title"]),
                         f"{e(g['short'])} {len(lst)} tools, most-starred first. Updated {nice_date(today.isoformat())}.")
        top = lst[0]
        intro = "".join(f"<p>{e(p)}</p>" for p in g["intro"])
        choose = "<ul>" + "".join(f"<li>{e(c)}</li>" for c in g["choose"]) + "</ul>"
        if g.get("source"):
            intro += f'<p>Source: <a href="{e(g["source"])}" rel="noopener">Android Developers documentation</a>.</p>'
        body = f"""<section class="sec prose"><h2>In short</h2>{intro}
<p>The most-starred tool here is <a href="../../tool/{slug_of(top)}/">{e(top['name'])}</a> by {e(owner(top))}, with {top['stars']:,} GitHub stars.</p>
<h2>How to choose</h2>{choose}</section>
<section class="sec"><h2 style="font-size:22px;letter-spacing:-.02em">The tools</h2>{list_block(lst, '../../', sponsor, 'Filter these tools')}</section>
<section class="sec"><h2 style="font-size:22px;letter-spacing:-.02em;margin-bottom:14px">Questions</h2>{faq_html(g['faq'])}</section>"""
        art = {"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["short"],
               "dateModified": today.isoformat(), "publisher": {"@type": "Organization", "name": BRAND}}
        dated = f"{g['title']} ({today.year})"
        write(f"guides/{g['slug']}/index.html", page(dated if len(dated) <= 60 else g["title"],
                                                     f"{g['short']} {len(lst)} tools compared, updated {nice_date(today.isoformat())}.",
                                                     f"guides/{g['slug']}/", band, body, "../../",
                                                     [art, item_list_ld(lst, g["title"]), faq_ld(g["faq"])], og_type="article"))

    # ---- New this week
    band = band_head("../", "new", crumbs("../", [("New this week", "")]), "New this week", "Tools added in the last seven days.")
    if new:
        body = f'<section class="sec"><div class="grid">{"".join(card(t, "../") for t in new)}</div></section>'
    else:
        body = (f'<section class="sec"><p class="empty">No new tools yet this week. The list is checked every morning; '
                f'<a href="{SUGGEST}" style="color:var(--accent-ink);text-decoration:underline">suggest one</a> if you know a good one.</p></section>')
    write("new/index.html", page(f"New AI agent tools for Android this week | {BRAND}",
                                 "Android MCP servers, agent skills and plugins added to ShipAgent in the last seven days, newest first.", "new/", band, body, "../"))

    # ---- Sponsor
    band = band_head("../", "sponsor", crumbs("../", [("Sponsor", "")]), f"Sponsor {BRAND}",
                     "Put your tool in front of Android developers choosing what to give their AI agent next.")
    body = f"""<section class="sec"><div class="price"><h2 style="margin:0 0 4px;font-size:22px">One sponsor a week</h2>
<p style="color:var(--muted);margin:0">One sponsor at a time, so your message is the only one on the page.</p>
<ul><li>Your name, a 40-character pitch and a link in the Sponsored spot on the home page, every job page, every guide and the all-tools list.</li>
<li>Seven full days, marked as sponsored and kept apart from the free listings.</li>
<li>Free listings stay ranked by GitHub stars. Sponsors never change that order.</li></ul>
<a class="btn-main" href="{SPONSOR_FORM}">Ask about a week {icon(ARROW, 16)}</a></div></section>
<section class="sec prose"><h2>Who reads {BRAND}</h2><p>Android developers who use AI coding agents such as Claude Code, Codex, Cursor and Gemini, looking for the next tool to add.
They arrive from search engines and AI chatbots answering questions like "how do I let Claude control my Android emulator".</p>
<p style="color:var(--muted);font-size:14px">{BRAND} is curated with AI assistance and checked by hand. We only take sponsors whose product is useful to Android developers.</p></section>"""
    write("sponsor/index.html", page(f"Sponsor {BRAND}", "Sponsor ShipAgent: put your tool in front of Android developers who use AI coding agents such as Claude Code, Codex and Cursor.", "sponsor/", band, body, "../"))

    # ---- About
    band = band_head("../", "", crumbs("../", [("How tools get listed", "")]), "How tools get listed",
                     "A script finds the tools every morning. A person decides what stays.")
    body = f"""<section class="sec prose"><p>Every morning a script searches GitHub for skills, MCP servers, plugins and agent rules that help build Android apps. A tool is listed when:</p>
<ul><li>its name or description is about Android work (Kotlin, Compose, adb, Gradle, Play Console, AdMob and the like),</li>
<li>it is made for an AI agent (Claude Code, Codex, Cursor, Gemini, Copilot or any MCP client),</li>
<li>it has at least 3 GitHub stars and was updated in the last year.</li></ul>
<p>Then a person reads the list. End-user apps, reverse-engineering kits and anything off-topic come off.
Tools are sorted by GitHub stars inside each job, and sponsors never change that order.</p>
<p>Know a tool that belongs here? <a href="{SUGGEST}">Suggest it</a>.</p></section>"""
    write("about/index.html", page(f"How tools get listed | {BRAND}", "How ShipAgent finds Android AI agent tools on GitHub every morning, and how each listing is reviewed by hand before it goes live.", "about/", band, body, "../"))

    # ---- 404 (GitHub Pages serves it for any missing path, so links are absolute)
    band = f"""{header(BASE, '')}<div class="wrap page-head"><h1>That page is not here</h1><p class="sub">It may have moved. Search the tools or start from the home page.</p>
<div class="actions"><a class="btn-main" href="{BASE}browse/">Browse all tools</a><a class="btn-ghost" href="{BASE}">Home</a></div></div>"""
    write("404.html", page(f"Page not found | {BRAND}", "Page not found.", "404.html", band, "", BASE))

    # ---- Feeds and machine-readable files
    feed_items = sorted(tools, key=lambda t: (t["first_seen"], t["stars"]), reverse=True)[:40]
    rss = "".join(
        f"<item><title>{e(t['name'])} ({e(SHELF[t['category']][1])})</title><link>{BASE}tool/{slug_of(t)}/</link>"
        f"<guid isPermaLink=\"false\">{e(t['repo'])}</guid><description>{e(t['description'])}</description>"
        f"<pubDate>{dt.datetime.fromisoformat(t['first_seen']).strftime('%a, %d %b %Y 04:17:00 +0000')}</pubDate></item>"
        for t in feed_items)
    write("feed.xml", f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{BRAND}: new AI agent tools for Android</title>'
          f"<link>{BASE}</link><description>New skills, MCP servers and plugins for Android development.</description>{rss}</channel></rss>\n")
    urls = ["", "browse/", "guides/", "new/", "sponsor/", "about/"] + [f"shelf/{s}/" for s in SHELF]
    urls += [f"guides/{g['slug']}/" for g in guides] + [f"tool/{slug_of(t)}/" for t in tools]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
          + "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{today.isoformat()}</lastmod></url>" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    lines = [f"# {BRAND}", "", f"> {len(tools)} open-source AI agent tools (skills, MCP servers, plugins) for Android app development, "
             f"sorted by job. Updated daily from GitHub and reviewed by hand. Last update {today.isoformat()}.", "", "## Guides", ""]
    lines += [f"- [{g['title']}]({BASE}guides/{g['slug']}/): {g['short']}" for g in guides]
    lines.append("")
    for slug, name, job, _ in SHELVES:
        lines += [f"## {name}", job, ""]
        lines += [f"- [{t['name']}]({BASE}tool/{slug_of(t)}/): {t['description']} ({t['kind']}, {t['stars']} GitHub stars, source {t['url']})"
                  for t in by_shelf[slug]]
        lines.append("")
    write("llms.txt", "\n".join(lines))
    write(".nojekyll", "")
    print(f"built {len(tools)} tools, {len(guides)} guides, {len(new)} new, {len(urls)} pages in sitemap")


if __name__ == "__main__":
    main()
