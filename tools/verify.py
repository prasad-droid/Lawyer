"""Static quality checks: links, images, offices, profiles, WhatsApp config."""
import os
import re
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pages = []
for dirpath, _, files in os.walk(ROOT):
    for name in files:
        if name.endswith(".html"):
            pages.append(os.path.join(dirpath, name))

broken = []
for page in pages:
    html = open(page, encoding="utf-8").read()
    for match in re.finditer(r'(?<![\w-])(?:href|src)="([^"]+)"', html):
        target = match.group(1)
        if target.startswith(("http:", "https:", "mailto:", "#", "data:")):
            continue
        target = target.split("#")[0].split("?")[0]
        if not target:
            continue
        resolved = os.path.normpath(os.path.join(os.path.dirname(page), unquote(target)))
        if not os.path.exists(resolved):
            broken.append((os.path.relpath(page, ROOT), target))

index_html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
contact_html = open(os.path.join(ROOT, "contact.html"), encoding="utf-8").read()
data_js = open(os.path.join(ROOT, "js", "data.js"), encoding="utf-8").read()
sitemap = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()

profiles = [f for f in os.listdir(os.path.join(ROOT, "profiles")) if f.endswith(".html")]
practices = [f for f in os.listdir(os.path.join(ROOT, "practice-areas")) if f.endswith(".html")]
articles_dir = os.path.join(ROOT, "articles")
articles = [f for f in os.listdir(articles_dir) if f.endswith(".html")] if os.path.isdir(articles_dir) else []

print("HTML pages:", len(pages))
print("Broken local links:", len(broken))
for page, target in broken[:20]:
    print("  ", page, "->", target)
print("Profile pages:", len(profiles), sorted(profiles))
print("Practice detail pages:", len(practices))
print("Article pages:", len(articles))
print("Office iframes in contact.html:", contact_html.count("<iframe"))
print("Get Directions links:", contact_html.count("maps/dir"))
print("Sitemap URLs:", sitemap.count("<loc>"))
print("WhatsApp number configurable:", "whatsapp:" in data_js and "wa.me/" in open(os.path.join(ROOT, "js", "main.js"), encoding="utf-8").read())
print("Portrait image files:", len([f for f in os.listdir(os.path.join(ROOT, "assets", "images", "team")) if f.lower().endswith((".svg", ".jpg", ".jpeg", ".webp"))]))

if broken:
    raise SystemExit(1)
