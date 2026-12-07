#!/usr/bin/env python3
"""Baut aus template.html eine einzelne, offline lauffähige index.html.

- {{i:name}} oder {{i:name:klasse}}  -> Inline-SVG-Icon (Lucide, ISC-Lizenz)
- /*FONTS*/                           -> eingebettete Schriften (Plus Jakarta Sans + Cormorant Garamond, OFL)
- {{poster}}                          -> eingebettetes Vorschaubild für das Video

Aufruf:  python3 _src/build.py
"""
import base64
import pathlib
import re
import sys

SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent / "index.html"

tpl = (SRC / "template.html").read_text(encoding="utf-8")

# ---- Schriften -----------------------------------------------------------
faces = []
for f in sorted((SRC / "fonts").glob("*.woff2")):
    m = re.search(r"latin-(\d+)-(normal|italic)", f.name)
    weight, style = m.group(1), m.group(2)
    family = "Serif" if f.name.startswith("cormorant") else "Jakarta"
    b64 = base64.b64encode(f.read_bytes()).decode()
    faces.append(
        "@font-face{font-family:'%s';font-style:%s;font-weight:%s;font-display:block;"
        "src:url(data:font/woff2;base64,%s) format('woff2')}" % (family, style, weight, b64)
    )
tpl = tpl.replace("/*FONTS*/", "\n".join(faces))

# ---- Icons ---------------------------------------------------------------
used = set()


def icon(m):
    name = m.group(1)
    cls = m.group(2) or ""
    path = SRC / "icons" / f"{name}.svg"
    if not path.exists():
        sys.exit(f"Icon fehlt: {name}")
    used.add(name)
    svg = path.read_text(encoding="utf-8")
    inner = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1).strip()
    inner = re.sub(r"\s+", " ", inner)
    # pathLength=1 erlaubt eine einheitliche "Zeichnen"-Animation für alle Formen
    inner = re.sub(r"<(path|circle|rect|line|polyline|polygon|ellipse)\b", r'<\1 pathLength="1"', inner)
    return (
        f'<svg class="ico {cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{inner}</svg>'
    )


tpl = re.sub(r"\{\{i:([a-z0-9-]+)(?::([^}]*))?\}\}", icon, tpl)

# ---- Video-Vorschaubild --------------------------------------------------
poster = base64.b64encode((SRC / "poster.jpg").read_bytes()).decode()
tpl = tpl.replace("{{poster}}", "data:image/jpeg;base64," + poster)

OUT.write_text(tpl, encoding="utf-8")
(SRC / "icons-used.txt").write_text("\n".join(sorted(used)) + "\n", encoding="utf-8")
print(f"OK -> {OUT}  ({OUT.stat().st_size/1024:.0f} KB, {len(used)} Icons)")
