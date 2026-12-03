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

## Open
- Newsletter: needs a free email-list account in the owner's name (Kit free plan, or Buttondown free up to 100
  subscribers). RSS feed works now.
- Payments for sponsors: Paystack (Stripe is not open to South African sign-ups). Sole proprietor = Starter Business,
  needs ID and a bank confirmation letter. Not needed until a sponsor asks.
- Google Search Console: owner signs in to verify the site so Google indexes it faster.
