"""Generates one clean-URL detail page per team member, practice area and article.
The content itself comes from js/data.js at page load.
Run:  python tools/generate_pages.py
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
index = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
data = open(os.path.join(ROOT, "js", "data.js"), encoding="utf-8").read()

header = index[index.index('  <a class="skip-link"'):index.index("  <main ")]
footer = index[index.index("  <footer "):index.index("  <a class=\"whatsapp-float\"")]
whatsapp = index[index.index("  <a class=\"whatsapp-float\""):index.index("</body>")]


def nest(snippet):
    """Point shared header/footer links one directory up."""
    snippet = re.sub(r'(?<![\w-])href="(?!https?:|#|mailto:)([^"]+)"', lambda m: 'href="../' + m.group(1) + '"', snippet)
    snippet = re.sub(r'(?<![\w-])src="(?!https?:)([^"]+)"', lambda m: 'src="../' + m.group(1) + '"', snippet)
    return snippet


header, footer = nest(header), nest(footer)

FONTS = ('  <link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">\n')


def slugs(section):
    start = data.index(section + ": [")
    match = re.search(r"\n  \],?\n", data[start:])
    end = start + match.start() if match else len(data)
    return re.findall(r'slug:\s*"([^"]+)"', data[start:end])


def build(folder, kind, slug, title):
    directory = os.path.join(ROOT, folder)
    os.makedirs(directory, exist_ok=True)
    description = "Detail page generated from content held in js/data.js."
    html = (
        '<!doctype html>\n<html lang="en" data-base="../">\n<head>\n'
        '  <meta charset="utf-8">\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '  <title>' + title + ' | Iustitia Law Chambers LLP</title>\n'
        '  <meta name="description" content="' + description + '">\n'
        '  <meta name="robots" content="index,follow">\n'
        '  <meta property="og:type" content="website">\n'
        '  <meta property="og:title" content="' + title + ' | Iustitia Law Chambers LLP">\n'
        '  <meta property="og:description" content="' + description + '">\n'
        '  <meta property="og:image" content="../assets/images/banners/hero-columns.svg">\n'
        '  <!-- Add a canonical link once the final production domain is confirmed. -->\n'
        '  <link rel="icon" type="image/svg+xml" href="../assets/images/logo/iustitia-mark.svg">\n'
        '  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.7.2/css/all.min.css">\n' + FONTS +
        '  <link rel="stylesheet" href="../css/style.css">\n'
        '  <link rel="stylesheet" href="../css/responsive.css">\n'
        '  <link rel="stylesheet" href="../css/animations.css">\n'
        '  <script src="../js/data.js" defer></script>\n'
        '  <script src="../js/main.js" defer></script>\n'
        '  <script src="../js/detail-pages.js" defer></script>\n'
        '</head>\n<body>\n' + header +
        '  <main id="mainContent">\n'
        '    <script>window.ILC_PAGE = { type: "' + kind + '", slug: "' + slug + '" };</script>\n'
        '    <section class="section">\n'
        '      <div class="container" id="detailRoot">\n'
        '        <noscript><p class="empty-state">This detail page requires JavaScript to read the content in js/data.js.</p></noscript>\n'
        '      </div>\n'
        '    </section>\n'
        '  </main>\n\n' + footer + '\n' + whatsapp + '</body>\n</html>\n'
    )
    path = os.path.join(directory, slug + ".html")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(html)
    print("built", os.path.relpath(path, ROOT))


for slug in slugs("team"):
    build("profiles", "profile", slug, "Profile")
for slug in slugs("practiceAreas"):
    build("practice-areas", "practice", slug, "Practice Area")
for slug in slugs("articles"):
    build("articles", "article", slug, "Publication")

print("Detail page generation complete.")
