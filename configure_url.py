"""Set the production URL before publishing the static site."""
import argparse
from html import escape
from pathlib import Path
import re
from urllib.parse import urlsplit

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("url", help="Public HTTPS site URL, including any repository path")
url = parser.parse_args().url.rstrip("/") + "/"
parts = urlsplit(url)
if (
    parts.scheme != "https"
    or not parts.hostname
    or parts.username
    or parts.password
    or parts.query
    or parts.fragment
    or re.search(r'[^A-Za-z0-9./:_~-]', url)
):
    parser.error("Use a public HTTPS site URL without a query or fragment.")

safe_url = escape(url, quote=True)
index = root / "index.html"
html = index.read_text(encoding="utf-8")
html = re.sub(
    r'  <link rel="canonical"[^\n]*\n  <meta property="og:url"[^\n]*\n', "", html
)
html = html.replace(
    "  <!-- Deployment URLs -->",
    f'  <link rel="canonical" href="{safe_url}">\n'
    f'  <meta property="og:url" content="{safe_url}">\n'
    "  <!-- Deployment URLs -->",
)
index.write_text(html, encoding="utf-8")

missing = root / "404.html"
html = missing.read_text(encoding="utf-8")
html = re.sub(r'(<a id="home" href=")[^"]*', lambda match: match[1] + safe_url, html)
missing.write_text(html, encoding="utf-8")

(root / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    f'  <url><loc>{safe_url}</loc></url>\n'
    '</urlset>\n',
    encoding="utf-8",
)
if parts.path == "/":
    (root / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {url}sitemap.xml\n", encoding="utf-8"
    )
else:
    (root / "robots.txt").unlink(missing_ok=True)
