# GitHub REST API: repository search

Official docs: https://docs.github.com/en/rest/search/search#search-repositories

- Endpoint: `GET https://api.github.com/search/repositories?q=...&sort=stars&per_page=50`
- Auth: `Authorization: Bearer <token>`. In Actions the workflow's `GITHUB_TOKEN`; locally `gh auth token`.
- Rate limit: 30 search requests a minute when authenticated (10 without). `find_tools.py` sleeps 2.5 s between
  its 26 queries and retries a 403/429 twice after 30 s.
- Qualifiers used: `in:name,description[,readme]`, `archived:false`, `fork:false`.
- Fields read per item: `full_name`, `name`, `html_url`, `description`, `stargazers_count`, `pushed_at`,
  `license.spdx_id`, `language`, `topics`.
- At most 1,000 results per query; we read the top 50 by stars.

Consumers: `scripts/find_tools.py`.
