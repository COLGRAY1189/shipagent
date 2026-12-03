"""Check every relative link and asset in site/ points at a file that exists. Exit 1 on any broken link."""
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

SITE = Path(__file__).resolve().parent.parent / "site"
bad = []
pages = list(SITE.rglob("*.html"))
for page in pages:
    if page.name == "404.html":
        continue  # uses absolute links to the live site
    text = page.read_text(encoding="utf-8")
    for ref in re.findall(r'(?:href|src)="([^"]+)"', text):
        if ref.startswith(("http", "#", "mailto:")):
            continue
        path = urlsplit(ref).path
        target = (page.parent / path).resolve()
        if target.is_dir() or path.endswith("/") or path == "":
            target = target / "index.html"
        if not target.exists():
            bad.append(f"{page.relative_to(SITE)} -> {ref}")
print(f"checked {len(pages)} pages, {len(bad)} broken links")
for b in bad[:20]:
    print("  ", b)
sys.exit(1 if bad else 0)
