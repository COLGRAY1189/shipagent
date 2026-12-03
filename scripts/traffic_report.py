"""Daily traffic report from Cloudflare Web Analytics, posted as a comment on the "Daily traffic report" issue.

Needs repository secrets CF_API_TOKEN (Account Analytics: Read) and CF_ACCOUNT_ID, and the site's
Web Analytics tag in data/site.json ("cf_site_tag"). Reads yesterday in South Africa time (UTC+2),
appends it to data/traffic.json, and prints the report as Markdown to stdout.
Standard library only. Dataset: rumPageloadEventsAdaptiveGroups (Cloudflare GraphQL Analytics API).
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HISTORY = ROOT / "data" / "traffic.json"
SAST = dt.timezone(dt.timedelta(hours=2))

QUERY = """
query($account: string!, $site: string!, $start: Time!, $end: Time!) {
  viewer { accounts(filter: {accountTag: $account}) {
    total: rumPageloadEventsAdaptiveGroups(limit: 1, filter: {siteTag: $site, datetime_geq: $start, datetime_lt: $end}) {
      count sum { visits } }
    pages: rumPageloadEventsAdaptiveGroups(limit: 5, orderBy: [count_DESC], filter: {siteTag: $site, datetime_geq: $start, datetime_lt: $end}) {
      count dimensions { requestPath } }
    refs: rumPageloadEventsAdaptiveGroups(limit: 5, orderBy: [count_DESC], filter: {siteTag: $site, datetime_geq: $start, datetime_lt: $end}) {
      count dimensions { refererHost } }
    countries: rumPageloadEventsAdaptiveGroups(limit: 5, orderBy: [count_DESC], filter: {siteTag: $site, datetime_geq: $start, datetime_lt: $end}) {
      count dimensions { countryName } }
  } }
}"""


def gql(token: str, variables: dict) -> dict:
    req = urllib.request.Request(
        "https://api.cloudflare.com/client/v4/graphql",
        data=json.dumps({"query": QUERY, "variables": variables}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json", "User-Agent": "shipagent-traffic/1"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        body = json.load(resp)
    if body.get("errors"):
        raise RuntimeError("; ".join(err.get("message", str(err)) for err in body["errors"]))
    return body["data"]["viewer"]["accounts"][0]


def top(rows: list[dict], key: str, blank: str) -> str:
    rows = [r for r in rows if r["count"]]
    if not rows:
        return "- none yet"
    return "\n".join(f"- {r['dimensions'][key] or blank}: {r['count']}" for r in rows)


def main() -> int:
    token, account = os.environ.get("CF_API_TOKEN", ""), os.environ.get("CF_ACCOUNT_ID", "")
    site = json.loads((ROOT / "data" / "site.json").read_text(encoding="utf-8")).get("cf_site_tag", "")
    if not (token and account and site):
        print("Traffic report skipped: CF_API_TOKEN, CF_ACCOUNT_ID or cf_site_tag is not set yet.", file=sys.stderr)
        return 2
    day = dt.datetime.now(SAST).date() - dt.timedelta(days=1)
    if len(sys.argv) > 1:
        day = dt.date.fromisoformat(sys.argv[1])
    start = dt.datetime.combine(day, dt.time(), SAST)
    end = start + dt.timedelta(days=1)
    fmt = lambda d: d.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")  # noqa: E731
    data = gql(token, {"account": account, "site": site, "start": fmt(start), "end": fmt(end)})
    total = data["total"][0] if data["total"] else {"count": 0, "sum": {"visits": 0}}
    views, visits = total["count"], total["sum"]["visits"]

    history = json.loads(HISTORY.read_text(encoding="utf-8")) if HISTORY.exists() else {}
    history[day.isoformat()] = {"page_views": views, "visits": visits}
    HISTORY.write_text(json.dumps(dict(sorted(history.items())), indent=1) + "\n", encoding="utf-8")

    week = [history.get((day - dt.timedelta(days=i)).isoformat(), {}).get("visits", 0) for i in range(6, -1, -1)]
    prev = history.get((day - dt.timedelta(days=1)).isoformat(), {}).get("visits")
    change = "" if prev is None else f" ({'+' if visits >= prev else ''}{visits - prev} compared with the day before)"
    print(f"""## Traffic for {day.strftime('%A %d %B %Y')} (South Africa time)

**{visits} visits, {views} page views**{change}

Last 7 days, visits per day: {', '.join(str(v) for v in week)} (total {sum(week)})

**Top pages**
{top(data['pages'], 'requestPath', '(unknown)')}

**Where visitors came from**
{top(data['refs'], 'refererHost', 'direct or unknown')}

**Countries**
{top(data['countries'], 'countryName', 'unknown')}

Source: Cloudflare Web Analytics. For @colgray1189""")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (urllib.error.URLError, RuntimeError, KeyError, IndexError) as err:
        print(f"Traffic report failed: {err}", file=sys.stderr)
        sys.exit(1)
