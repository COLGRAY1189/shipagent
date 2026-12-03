# Status

## 2026-12-03: launch
Built from Alex Finn's video "Grok Bot just built me an autonomous business" (13 Oct 2026): an agent builds a small
directory site, keeps it updated, and earns from sponsor slots and a newsletter.

### Why this niche (evidence read 2026-12-03)
- agentusecases.ai (the video's site): $500/week sponsor slot, "3 sold", 5,345 email subscribers, ~3,387 visits a day.
  Its traffic comes from the owner's ~500k X followers; we have no audience, so we rely on search and AI chatbots.
- claudemarketplaces.com: 3 paid "Featured" sponsors live on the home page today.
- skillsdirectory.com: founder sponsor slot $299/month (3 slots); claudeskills.info: $299 per newsletter issue.
- Android-specific gap: composables.com/skills (321 skills) and Google's own developer.android.com skills page cover
  Compose code; nobody sorts tools by the job of shipping an app (device control, Play Store, AdMob, Gradle).
- GitHub search counts: "android mcp server" 1,061 repos; "android claude skill" 607.

### Free stack
- GitHub Pages + Actions (public repo, free). Pages' terms bar sites "primarily directed at commercial transactions";
  a free directory with one sponsor line is not that, but if sponsors grow, move to Cloudflare Pages (free plan, the
  owner already has an account).
- No domain bought (free-only rule).

### Hand review
26 queries returned 248 candidates; 87 left out by hand (end-user apps, reverse engineering, off-topic, unsuitable
wording) and listed in `data/curation.json`. 162 listed at launch.

## 2026-12-03: SEO pass
- Search terms from Google autocomplete (read 2026-12-03): android mcp server, mcp server android studio,
  mcp server android emulator, android emulator mcp claude code, adb mcp, claude code android studio / emulator,
  android agent skills, awesome android agent skills, jetpack compose claude skill, google play console mcp server,
  best ai agent android studio.
- Guides renamed to those terms; new guides: Claude Code for Android, ADB MCP servers, Android emulator MCP,
  Android Studio MCP (source: developer.android.com/studio/gemini/add-mcp-server, HTTP endpoints only, no stdio).
- `scripts/check_seo.py`: 378 problems before, 0 after (188 pages). Runs in the daily build with `check_links.py`.
- Share image `assets/og.png` (1200x630) rendered from `design/og.html` with headless Chrome.
- After publishing: Google Search Console verification needs the owner's Google sign-in; then submit sitemap.xml.

## 2026-12-03: live
- Live at https://colgray1189.github.io/shipagent/ (GitHub Pages, workflow build). Actions upgraded to checkout v7,
  setup-python v7, configure-pages v6, upload-pages-artifact v5, deploy-pages v5 (Node 20 deprecation warning).
- Daily AI manager: cloud routine trig_013A5Eo6bHQ8Rcx9XVfMopYK, 05:30 UTC, Sonnet 5.5, no connectors; log in docs/manager-log.md.
- Daily traffic report: .github/workflows/traffic.yml, 05:00 UTC, comments on the 'Daily traffic report' issue.
  Waiting on: Cloudflare Web Analytics site for colgray1189.github.io, CF_API_TOKEN secret (template 'Read analytics &
  logs', read-only), CF_ACCOUNT_ID secret (0667657dfd3c4319f99d9545adff4236; setting it from here was blocked), then
  cf_beacon_token and cf_site_tag in data/site.json. Verified 2026-12-03: 3 test visits (Chrome, from ZA) came back in a report for that day with correct pages and country;
  dataset rumPageloadEventsAdaptiveGroups, fields requestPath / refererHost / countryName, filter siteTag. Owner watches the repo
  and each report @mentions colgray1189 so GitHub emails it.

## Open
- Newsletter: needs a free email-list account in the owner's name (Kit free plan, or Buttondown free up to 100
  subscribers). RSS feed works now.
- Payments for sponsors: Paystack (Stripe is not open to South African sign-ups). Sole proprietor = Starter Business,
  needs ID and a bank confirmation letter. Not needed until a sponsor asks.
- Google Search Console: done 2026-12-03 under colgray1189@gmail.com. URL-prefix property https://colgray1189.github.io/shipagent/,
  verified by HTML meta tag (data/site.json google_site_verification; keep it). sitemap.xml submitted ('submitted successfully',
  first status 'Couldn't fetch' while pending; the file serves 200, 187 URLs, to a Googlebot user agent). Home page sent to the
  priority crawl queue. Re-check the Sitemaps page in a few days.
