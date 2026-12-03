"""Generates one clean-URL detail page per team member, practice area and article.
The content itself comes from js/data.js at page load.
Run:  python tools/generate_pages.py
"""
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
index = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
data = open(os.path.join(ROOT, "js", "data.js"), encoding="utf-8").read()

header = index[index.index('  <a class="skip-link"'):index.index("  <main ")]
footer = index[index.index("  <footer "):index.index("</body>")].rstrip() + "\n"


def nest(snippet):
    """Point shared header/footer links one directory up."""
    snippet = re.sub(r'(?<![\w-])href="(?!https?:|#|mailto:)([^"]+)"', lambda m: 'href="../' + m.group(1) + '"', snippet)
    snippet = re.sub(r'(?<![\w-])src="(?!https?:)([^"]+)"', lambda m: 'src="../' + m.group(1) + '"', snippet)
    return snippet


header, footer = nest(header), nest(footer)

FONTS = ('  <link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">\n')


def section_objects(section):
    """Return the top-level object literals inside a js/data.js collection."""
    start = data.index(section + ": [")
    open_index = data.index("[", start)
    depth = 0
    in_string = False
    escaped = False
    end_index = len(data)
    for i in range(open_index, len(data)):
        char = data[i]
        if in_string:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
        elif char == '"':
            in_string = True
        elif char == "[":
            depth += 1
        elif char == "]":
            depth -= 1
            if depth == 0:
                end_index = i
                break
    body = data[open_index + 1:end_index]

    objects = []
    depth = 0
    in_string = False
    escaped = False
    object_start = None
    for i, char in enumerate(body):
        if in_string:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_string = False
        elif char == '"':
            in_string = True
        elif char == "{":
            if depth == 0:
                object_start = i
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0 and object_start is not None:
                objects.append(body[object_start:i + 1])
                object_start = None
    return objects


def field(literal, name):
    match = re.search(r'\b' + name + r':\s*"((?:[^"\\]|\\.)*)"', literal)
    if not match:
        return ""
    return match.group(1).replace('\\"', '"').replace("\\\\", "\\")


def clamp(text, limit=158):
    """Keep meta descriptions to a useful search-result length."""
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= limit:
        return text
    shortened = text[:limit].rsplit(" ", 1)[0].rstrip(" ,.;:-")
    return shortened + "..."


def attributes(text):
    return html.escape(text, quote=True)


def build(folder, kind, slug, title, description):
    directory = os.path.join(ROOT, folder)
    os.makedirs(directory, exist_ok=True)
    safe_title = attributes(title + " | Iustitia Law Chambers LLP")
    safe_description = attributes(description)
    html_document = (
        '<!doctype html>\n<html lang="en" data-base="../">\n<head>\n'
        '  <meta charset="utf-8">\n'
        '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '  <title>' + safe_title + '</title>\n'
        '  <meta name="description" content="' + safe_description + '">\n'
        '  <meta name="robots" content="index,follow">\n'
        '  <meta property="og:type" content="website">\n'
        '  <meta property="og:title" content="' + safe_title + '">\n'
        '  <meta property="og:description" content="' + safe_description + '">\n'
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
        '      <div class="container" id="detailRoot"></div>\n'
        '    </section>\n'
        '  </main>\n\n' + footer + '</body>\n</html>\n'
    )
    path = os.path.join(directory, slug + ".html")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(html_document)
    print("built", os.path.relpath(path, ROOT))


for literal in section_objects("team"):
    slug = field(literal, "slug")
    name = field(literal, "name")
    designation = field(literal, "designation")
    intro = field(literal, "intro")
    title = name + (" — " + designation if designation else "")
    description = clamp(intro or (name + " at Iustitia Law Chambers LLP."))
    build("profiles", "profile", slug, title, description)

for literal in section_objects("practiceAreas"):
    slug = field(literal, "slug")
    title = field(literal, "title")
    description = clamp(field(literal, "description"))
    build("practice-areas", "practice", slug, title, description)

for literal in section_objects("articles"):
    slug = field(literal, "slug")
    title = field(literal, "title")
    description = clamp(field(literal, "summary"), limit=200)
    build("articles", "article", slug, title, description)

print("Detail page generation complete.")
