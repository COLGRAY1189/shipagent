# ShipAgent

AI agent tools (skills, MCP servers, plugins) for building Android apps, sorted by the job they do.
Live at https://colgray1189.github.io/shipagent/

## How it runs by itself
- `.github/workflows/daily.yml` runs every morning at 06:17 South Africa time: it searches GitHub
  (`scripts/find_tools.py`), saves `data/tools.json`, rebuilds the site (`scripts/build_site.py`) and publishes it.
- `data/curation.json` is the hand review: tools to leave out, shelf fixes and description rewrites.
- Visitors suggest tools and ask about sponsoring through the GitHub issue forms.

## Run it locally
```
python -I scripts/find_tools.py   # about 2 minutes, needs `gh auth login`
python -I scripts/build_site.py   # writes site/
python -m http.server 8766 --directory site
```

Curated with AI assistance and reviewed by hand.
