"""Generates sitemap.xml and robots.txt.
Set SITE_URL to the final domain before publication, then run:
python tools/generate_seo.py
"""
import os
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Domain used for the generated sitemap and robots.txt.
SITE_URL = "https://www.iustitialawchambers.example/"
TODAY = date.today().isoformat()

SKIP = {"index.html"}
pages = []
for dirpath, _, filenames in os.walk(ROOT):
    for name in filenames:
        if not name.endswith(".html"):
            continue
        path = os.path.join(dirpath, name)
        rel = os.path.relpath(path, ROOT).replace("\\", "/")
        if rel in SKIP:
            continue
        url = SITE_URL + rel
        pages.append(url)

pages.insert(0, SITE_URL)
pages.sort()

sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for url in pages:
    sitemap.append("  <url>\n    <loc>" + url + "</loc>\n    <lastmod>" + TODAY + "</lastmod>\n  </url>")
sitemap.append("</urlset>")
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as fh:
    fh.write("\n".join(sitemap) + "\n")

robots = ("User-agent: *\nAllow: /\n\n"
          "# Sitemap URL for this deployment.\n"
          "Sitemap: " + SITE_URL + "sitemap.xml\n")
with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as fh:
    fh.write(robots)

print("Generated sitemap.xml with", len(pages), "URLs and robots.txt")
