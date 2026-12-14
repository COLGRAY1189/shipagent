"""Find AI agent tools for Android app builders on GitHub and merge them into data/tools.json.

Runs daily in GitHub Actions (GITHUB_TOKEN) or locally (`gh auth token`). Standard library only.
Every listing keeps the date it was first seen, so the site can show what is new.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "tools.json"

# Each query targets one kind of agent tool that touches Android work.
QUERIES = [
    '"android" mcp in:name,description',
    "adb mcp in:name,description",
    "android emulator mcp in:name,description",
    "mobile mcp in:name,description",
    '"android" skill claude in:name,description,readme',
    '"android skills" in:name,description',
    '"jetpack compose" skill in:name,description',
    '"jetpack compose" agent in:name,description',
    "kotlin claude skill in:name,description",
    "kotlin mcp in:name,description",
    "gradle mcp in:name,description",
    '"google play" mcp in:name,description',
    '"play store" mcp in:name,description',
    '"play console" agent in:name,description',
    "aso mcp in:name,description",
    "admob mcp in:name,description",
    "firebase mcp in:name,description",
    "revenuecat skill in:name,description",
    '"android" cursor rules in:name,description',
    '"android" agents.md in:name,description',
    '"android" claude plugin in:name,description',
    '"android studio" mcp in:name,description',
    "logcat mcp in:name,description",
    "appium mcp in:name,description",
    "maestro mcp in:name,description",
    "kotlin multiplatform skill in:name,description",
]

# Must appear in the repo name or description itself, not only in its topics.
ANDROID_WORDS = re.compile(
    r"\b(android|kotlin|jetpack|compose|adb|gradle|logcat|google play|play store|play console|admob|"
    r"revenuecat|apk|aab|kmp|appium|maestro)\b",
    re.I,
)
# "Runs on macOS, Windows, Linux & Android" is an end-user app, not a tool for building Android apps.
PLATFORM_LIST = re.compile(r"\b(macos|windows|linux|ios|web|desktop)\b[^.]{0,40}\bandroid\b", re.I)
DEV_WORDS = re.compile(
    r"\b(adb|emulator|devices?|kotlin|compose|gradle|develop\w*|test\w*|automat\w*|control\w*|debug\w*|"
    r"simulators?|apps?)\b",
    re.I,
)
CURATION_FILE = ROOT / "data" / "curation.json"
AGENT_WORDS = re.compile(
    r"\b(mcp|model context protocol|skill|skills|claude|agent|agents|cursor|copilot|codex|gemini|llm|ai|"
    r"rules|plugin|prompt|prompts)\b",
    re.I,
)
# Listings with any of these words are left out, whatever they mean in context.
BLOCKED = re.compile(
    r"\b(fuck\w*|shit\w*|porn\w*|nsfw|sex\w*|nude\w*|casino|gambl\w*|betting|crack(ed)?|keygen|cheat\w*|"
    r"hack(ed|ing)?|exploit\w*|spyware|stalker\w*|malware|phish\w*|bypass\w*|piracy|pirate\w*|"
    r"drug\w*|weed|kill\w*|weapon\w*|gun\w*|footgun\w*|steroid\w*|drunk\w*|dealer\w*|stablecoin\w*|"
    r"crypto\w*|airdrop|mitm|frida|reverse.engineer\w*|decompil\w*|rooted|rooting|ticket.grabbing|scalp\w*|telegram bot|whatsapp spam|bot farm)\b",
    re.I,
)

CATEGORIES = [
    ("device", "Phone & emulator control",
     r"\b(adb|device|emulator|logcat|screenshot|ui automator|uiautomator|tap|appium|maestro|"
     r"mobile-mcp|mobile mcp|automation|accessibility service)\b"),
    ("release", "Play Store & release",
     r"\b(google play|play store|play console|publish\w*|release|aso|store listing|fastlane|bundle|aab|"
     r"app store optim\w*|review\w*)\b"),
    ("money", "Ads, billing & analytics",
     r"\b(admob|ads?|revenuecat|billing|subscription\w*|in-app purchase\w*|monetiz\w*|firebase|analytics|"
     r"crashlytics)\b"),
    ("build", "Gradle, build & dependencies",
     r"\b(gradle|build|dependenc\w*|agp|r8|proguard|ci|github actions|version catalog)\b"),
    ("testing", "Testing & debugging",
     r"\b(test\w*|debug\w*|crash\w*|lint|detekt|ktlint|profil\w*|perf\w*|bug\w*)\b"),
    ("ui", "Compose & UI",
     r"\b(compose|jetpack compose|ui|ux|material|design|layout|animation\w*|figma|icon\w*|theme)\b"),
    ("code", "Kotlin code & architecture",
     r"\b(kotlin|architecture|mvvm|clean architecture|hilt|room|coroutine\w*|flow|ktor|kmp|"
     r"multiplatform|refactor\w*)\b"),
    ("docs", "Docs & learning",
     r"\b(docs?|documentation|developer\.android|learn\w*|guide\w*|reference|knowledge)\b"),
]

KINDS = [
    ("MCP server", r"\b(mcp|model context protocol)\b"),
    ("Plugin", r"\bplugin\b"),
    ("Skill", r"\bskills?\b"),
    ("Rules", r"\b(rules|agents\.md|cursorrules|instructions)\b"),
    ("Agent", r"\bagents?\b"),
]


def token() -> str:
    tok = os.environ.get("GITHUB_TOKEN", "")
    if tok:
        return tok
    try:
        return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def search(query: str, tok: str) -> list[dict]:
    params = urllib.parse.urlencode({"q": f"{query} archived:false fork:false", "sort": "stars", "per_page": 50})
    req = urllib.request.Request(
        f"https://api.github.com/search/repositories?{params}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "shipagent-finder/1",
                 **({"Authorization": f"Bearer {tok}"} if tok else {})},
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.load(resp).get("items", [])
        except urllib.error.HTTPError as err:
            if err.code in (403, 429) and attempt < 2:
                time.sleep(30)
                continue
            print(f"  query failed ({err.code}): {query}", file=sys.stderr)
            return []
        except urllib.error.URLError as err:
            print(f"  network error: {err.reason}", file=sys.stderr)
            return []
    return []


# "No MCP" or "without an MCP server" says what a tool is not, so it must not make it an MCP server.
NOT_MCP = re.compile(r"\b(no|without( an?)?|not an?|instead of( an?)?)\s+(mcp|model context protocol)( servers?)?\b", re.I)


def classify(text: str, table: list[tuple]) -> str:
    if table is KINDS:
        text = NOT_MCP.sub(" ", text)
    for row in table:
        if re.search(row[-1], text, re.I):
            return row[0]
    return table[-1][0]


def tidy(desc: str) -> str:
    desc = re.sub(r":[a-z0-9_+-]+:", "", desc or "")  # GitHub emoji shortcodes
    desc = re.sub(r"[\U0001F000-\U0001FAFF☀-➿]", "", desc)
    desc = re.sub(r"\s+", " ", desc).strip()
    return desc[:220].rstrip() + ("…" if len(desc) > 220 else "")


def mostly_english(text: str) -> bool:
    letters = [c for c in text if c.isalpha()]
    return bool(letters) and sum(c.isascii() for c in letters) / len(letters) > 0.9


def keep(repo: dict, cutoff: dt.datetime, excluded: set[str]) -> bool:
    desc = repo.get("description") or ""
    own = f"{repo['full_name']} {desc}"
    text = f"{own} {' '.join(repo.get('topics') or [])}"
    if repo["full_name"].lower() in excluded or not desc or not mostly_english(desc) or BLOCKED.search(text):
        return False
    if repo.get("stargazers_count", 0) < 3:
        return False
    pushed = dt.datetime.fromisoformat(repo["pushed_at"].replace("Z", "+00:00"))
    if pushed < cutoff:
        return False
    if PLATFORM_LIST.search(desc) and not re.search(r"\b(adb|emulator|devices?|automat\w*|control\w*)\b", desc, re.I):
        return False
    return bool(ANDROID_WORDS.search(own) and AGENT_WORDS.search(text) and DEV_WORDS.search(text))


def main() -> int:
    today = dt.date.today().isoformat()
    cutoff = dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=365)
    data = json.loads(DATA.read_text(encoding="utf-8")) if DATA.exists() else {"tools": []}
    cur = json.loads(CURATION_FILE.read_text(encoding="utf-8")) if CURATION_FILE.exists() else {}
    excluded = {r.lower() for r in cur.get("exclude", [])}
    cat_fix = {k.lower(): v for k, v in cur.get("category", {}).items()}
    desc_fix = {k.lower(): v for k, v in cur.get("description", {}).items()}
    known = {t["repo"].lower(): t for t in data["tools"] if t["repo"].lower() not in excluded}
    tok = token()
    added = updated = 0
    for i, query in enumerate(QUERIES, 1):
        items = search(query, tok)
        print(f"[{i}/{len(QUERIES)}] {len(items):3d} results  {query}")
        for repo in items:
            if not keep(repo, cutoff, excluded):
                known.pop(repo["full_name"].lower(), None)  # a listing that stops qualifying comes off
                continue
            text = f"{repo['full_name']} {repo['description']} {' '.join(repo.get('topics') or [])}"
            entry = {
                "repo": repo["full_name"],
                "name": repo["name"],
                "url": repo["html_url"],
                "description": tidy(repo["description"]),
                "stars": repo["stargazers_count"],
                "updated": repo["pushed_at"][:10],
                "license": (repo.get("license") or {}).get("spdx_id") or "",
                "language": repo.get("language") or "",
                "topics": (repo.get("topics") or [])[:8],
                "kind": classify(text, KINDS),
                "category": classify(text, CATEGORIES),
            }
            key = repo["full_name"].lower()
            entry["category"] = cat_fix.get(key, entry["category"])
            entry["description"] = desc_fix.get(key, entry["description"])
            old = known.get(key)
            if old:
                entry["first_seen"] = old.get("first_seen", today)
                old.update(entry)
                updated += 1
            else:
                entry["first_seen"] = today
                known[repo["full_name"].lower()] = entry
                added += 1
        time.sleep(2.5)  # search API allows 30 requests a minute
    for key, tool in known.items():  # curation also reaches listings this run did not see
        tool["category"] = cat_fix.get(key, tool["category"])
        tool["description"] = desc_fix.get(key, tool["description"])
    tools = sorted(known.values(), key=lambda t: (-t["stars"], t["repo"].lower()))
    data = {"generated": today, "launch": data.get("launch", today), "tools": tools}
    DATA.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"done: {len(tools)} listed, {added} new, {updated} refreshed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
