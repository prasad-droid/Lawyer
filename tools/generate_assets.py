"""Generates the local SVG stand-in artwork used by the website.
Run:  python tools/generate_assets.py
Replace any generated file with a firm-approved image of the same name.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "assets", "images")
for folder in ("logo", "team", "offices", "banners", "icons"):
    os.makedirs(os.path.join(IMG, folder), exist_ok=True)


def save(path, content):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(content.strip() + "\n")
    print("wrote", os.path.relpath(path, ROOT))


# ---------- Brand mark ----------
save(os.path.join(IMG, "logo", "iustitia-mark.svg"), """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" role="img" aria-label="Iustitia Law Chambers monogram">
  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#D0B27A"/><stop offset="1" stop-color="#8A6A3C"/></linearGradient></defs>
  <circle cx="100" cy="100" r="92" fill="none" stroke="url(#g)" stroke-width="2"/>
  <circle cx="100" cy="100" r="82" fill="none" stroke="url(#g)" stroke-width="0.7" opacity="0.6"/>
  <path d="M100 40v112M74 52h52M100 52 62 74h76L100 52z" fill="none" stroke="url(#g)" stroke-width="2.4" stroke-linejoin="round"/>
  <path d="M62 74 46 116h32L62 74zm76 0-16 42h32l-16-42z" fill="none" stroke="url(#g)" stroke-width="2"/>
  <path d="M42 116q20 22 40 0m36 0q20 22 40 0" fill="none" stroke="url(#g)" stroke-width="2"/>
  <path d="M100 128q-18 20-34 6m34-6q18 20 34 6" fill="none" stroke="url(#g)" stroke-width="1.6"/>
  <circle cx="100" cy="146" r="5" fill="url(#g)"/>
</svg>""")

# ---------- Hero banner: classical architectural columns ----------
save(os.path.join(IMG, "banners", "hero-columns.svg"), """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#20201e"/><stop offset="0.6" stop-color="#121212"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>
    <linearGradient id="stone" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#4a453c"/><stop offset="0.28" stop-color="#24231f"/><stop offset="0.7" stop-color="#333028"/><stop offset="1" stop-color="#151412"/></linearGradient>
    <linearGradient id="cap" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#554d40"/><stop offset="1" stop-color="#1b1a17"/></linearGradient>
    <radialGradient id="glow"><stop stop-color="#D0B27A" stop-opacity="0.34"/><stop offset="1" stop-color="#D0B27A" stop-opacity="0"/></radialGradient>
    <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="3" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>
  </defs>
  <rect width="1600" height="900" fill="url(#sky)"/>
  <ellipse cx="1180" cy="150" rx="720" ry="520" fill="url(#glow)"/>
  <g opacity="0.5">
    <path d="M120 250h1360v22H120zM120 272h1360v10H120z" fill="#2b2822"/>
    <path d="M150 282h1300v16H150z" fill="#191714"/>
  </g>
  <g opacity="0.92">
    <!-- far colonnade -->
    <g fill="#1c1b18">
      <rect x="120" y="320" width="46" height="430"/><rect x="300" y="320" width="46" height="430"/>
      <rect x="480" y="320" width="46" height="430"/><rect x="660" y="320" width="46" height="430"/>
      <rect x="840" y="320" width="46" height="430"/><rect x="1020" y="320" width="46" height="430"/>
      <rect x="1200" y="320" width="46" height="430"/><rect x="1380" y="320" width="46" height="430"/>
    </g>
    <!-- near columns with capitals and bases -->
    <g>
      <rect x="215" y="298" width="120" height="24" fill="url(#cap)"/><rect x="228" y="322" width="94" height="470" fill="url(#stone)"/><rect x="205" y="792" width="140" height="30" fill="url(#cap)"/>
      <rect x="575" y="298" width="120" height="24" fill="url(#cap)"/><rect x="588" y="322" width="94" height="470" fill="url(#stone)"/><rect x="565" y="792" width="140" height="30" fill="url(#cap)"/>
      <rect x="935" y="298" width="120" height="24" fill="url(#cap)"/><rect x="948" y="322" width="94" height="470" fill="url(#stone)"/><rect x="925" y="792" width="140" height="30" fill="url(#cap)"/>
      <rect x="1295" y="298" width="120" height="24" fill="url(#cap)"/><rect x="1308" y="322" width="94" height="470" fill="url(#stone)"/><rect x="1285" y="792" width="140" height="30" fill="url(#cap)"/>
    </g>
    <g stroke="#0e0d0c" stroke-width="2" opacity="0.55">
      <path d="M248 330v460M266 330v460M284 330v460M302 330v460"/>
      <path d="M608 330v460M626 330v460M644 330v460M662 330v460"/>
      <path d="M968 330v460M986 330v460M1004 330v460M1022 330v460"/>
      <path d="M1328 330v460M1346 330v460M1364 330v460M1382 330v460"/>
    </g>
  </g>
  <rect x="0" y="822" width="1600" height="78" fill="#0d0d0c"/>
  <path d="M0 822h1600" stroke="#B08D57" stroke-opacity="0.28"/>
  <rect width="1600" height="900" filter="url(#grain)" opacity="0.055"/>
</svg>""")

save(os.path.join(IMG, "banners", "inner-banner.svg"), """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 500" preserveAspectRatio="xMidYMid slice">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#1c1b18"/><stop offset="1" stop-color="#101010"/></linearGradient>
    <radialGradient id="g"><stop stop-color="#B08D57" stop-opacity="0.24"/><stop offset="1" stop-color="#B08D57" stop-opacity="0"/></radialGradient>
  </defs>
  <rect width="1600" height="500" fill="url(#bg)"/>
  <ellipse cx="1240" cy="120" rx="520" ry="360" fill="url(#g)"/>
  <g fill="#24231f" opacity="0.85">
    <rect x="980" y="70" width="90" height="430"/><rect x="1160" y="70" width="90" height="430"/><rect x="1340" y="70" width="90" height="430"/>
  </g>
  <g stroke="#B08D57" stroke-opacity="0.16"><path d="M0 430h1600M0 70h1600"/></g>
</svg>""")

# ---------- Office / editorial stand-in ----------
save(os.path.join(IMG, "offices", "office-placeholder.svg"), """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 900" role="img" aria-label="Office photograph placeholder">
  <defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#20201e"/><stop offset="1" stop-color="#0f0f0f"/></linearGradient></defs>
  <rect width="1200" height="900" fill="url(#b)"/>
  <g fill="none" stroke="#B08D57" stroke-opacity="0.28">
    <rect x="180" y="180" width="840" height="540"/>
    <path d="M180 300h840M360 180v540M840 180v540"/>
    <path d="M240 720l180-180 120 90 180-210 240 300"/>
  </g>
  <circle cx="600" cy="420" r="52" fill="none" stroke="#D0B27A" stroke-opacity="0.45"/>
  <text x="600" y="820" text-anchor="middle" font-family="Georgia, serif" font-size="24" letter-spacing="8" fill="#D0B27A">OFFICE PHOTOGRAPH PLACEHOLDER</text>
</svg>""")

# ---------- Team portrait stand-ins ----------
people = [
    ("pathan", "IP", "ADV. I. M. PATHAN"),
    ("roshani", "RSK", "ADV. R. SHRINATH KHARVAR"),
    ("sangani", "DS", "DHARMESH SANGANI"),
    ("harish", "HKM", "ADV. HARISH KUMAR M.C."),
    ("sonu", "SM", "ADV. Adv. Sonu K Malnad"),
    ("rakshanda", "RU", "ADV. RAKSHANDA UPADHYAY"),
    ("shagufta", "SS", "SHAIKH SHAGUFTA"),
]
for slug, initials, label in people:
    save(os.path.join(IMG, "team", slug + ".svg"), """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 1000" role="img" aria-label="Professional portrait placeholder">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#23231f"/><stop offset="0.55" stop-color="#141414"/><stop offset="1" stop-color="#0d0d0d"/></linearGradient>
    <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#D0B27A"/><stop offset="1" stop-color="#8A6A3C"/></linearGradient>
  </defs>
  <rect width="800" height="1000" fill="url(#bg)"/>
  <g stroke="url(#gold)" stroke-opacity="0.18"><path d="M80 120h640M80 880h640"/><path d="M120 80v840M680 80v840"/></g>
  <circle cx="400" cy="450" r="170" fill="none" stroke="url(#gold)" stroke-width="2"/>
  <circle cx="400" cy="450" r="152" fill="none" stroke="url(#gold)" stroke-opacity="0.45"/>
  <text x="400" y="500" text-anchor="middle" font-family="Georgia, serif" font-size="132" letter-spacing="4" fill="url(#gold)">%s</text>
  <path d="M300 640h200" stroke="url(#gold)" stroke-width="1.5"/>
  <text x="400" y="700" text-anchor="middle" font-family="Georgia, serif" font-size="26" letter-spacing="3" fill="#D0B27A">%s</text>
  <text x="400" y="744" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" letter-spacing="5" fill="#8C8579">PORTRAIT PLACEHOLDER</text>
</svg>""" % (initials, label))

# ---------- Practice area icons ----------
icons = {
    "scale": '<path d="M24 7v34M10 13h28M24 13 9 21h30L24 13zM9 21 4 34h10L9 21zm30 0-5 13h10l-5-13zM6 41h36M14 34q10 10 20 0"/>',
    "justice": '<path d="M9 9h30M24 9v16M18 25h12M14 39l20-20M28 7l12 12M35 15l-4 4M18 39h20M14 43h28"/>',
    "building": '<path d="M8 42V13l16-6 16 6v29M4 42h40M15 19h5m8 0h5M15 27h5m8 0h5M15 35h5m8 0h5M20 42v-7h8v7"/>',
    "finance": '<ellipse cx="24" cy="14" rx="14" ry="6"/><path d="M10 14v8c0 3.3 6.3 6 14 6s14-2.7 14-6v-8M10 22v8c0 3.3 6.3 6 14 6s14-2.7 14-6v-8"/>',
    "film": '<rect x="6" y="10" width="36" height="28" rx="2"/><path d="M6 18h36M6 30h36M14 10v28M34 10v28M17 18v4m7-4v4m7-4v4m-14 8v4m7-4v4m7-4v4"/>',
    "home": '<path d="M6 22 24 8l18 14M10 20v22h28V20M20 42V30h8v12"/>',
}
for name, paths in icons.items():
    save(os.path.join(IMG, "icons", name + ".svg"), """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" fill="none" stroke="#B08D57" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" role="img" aria-hidden="true">%s</svg>""" % paths)

print("Asset generation complete.")
