#!/usr/bin/env python3
"""Wandelt die SVG-Quellen in icons/ in Android-Ressourcen um.

Pro SVG entstehen zwei Vector-Drawables (_black, _white) in
app/src/main/res/drawable, dazu drawable.xml / appfilter.xml (res/xml und assets),
eine Namensliste fuer die Vorschau-Activity und das App-Icon.

Aufruf:  python3 tools/build_pack.py
Die erzeugten Dateien sind in .gitignore und werden im Build (GitHub Action) neu erzeugt.
"""
import re
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "icons"
MAIN = ROOT / "app" / "src" / "main"
RES = MAIN / "res"
ASSETS = MAIN / "assets"

# Ordnername -> Anzeigename im Icon-Picker des Launchers (Reihenfolge = Anzeigereihenfolge)
APPS = [
    ("sport", "Sport · Nobi"),
    ("parfum", "Parfüm · Hana"),
    ("wohnen", "Wohnen · Sumi"),
    ("ausgaben", "Ausgaben"),
    ("kura", "Speichern · Kura"),
    ("sammlung", "Sammlung"),
]
# Anycons-Look: Motive sitzen kleiner im Raster und haben duennere Linien.
# Gemessen am Screenshot: Anycons-Glyph ~11 von 24 Einheiten, Strich ~0.8 Einheiten.
# Gestaltet wird auf 24er-Raster (Motiv ~16-18 breit); der Build skaliert alles um SCALE.
SCALE = 0.67
STROKE_WIDTH = "1.2"        # vor Skalierung; sichtbar ~0.8 Einheiten
APP_ICON_STROKE = "1.75"
NS = "{http://www.w3.org/2000/svg}"
ANDROID_NS = 'xmlns:android="http://schemas.android.com/apk/res/android"'


def f(x: float) -> str:
    return ("%.3f" % x).rstrip("0").rstrip(".") or "0"


def circle(cx, cy, r):
    return (f"M{f(cx - r)},{f(cy)}a{f(r)},{f(r)} 0 1,0 {f(2 * r)},0"
            f"a{f(r)},{f(r)} 0 1,0 {f(-2 * r)},0z")


def ellipse(cx, cy, rx, ry):
    return (f"M{f(cx - rx)},{f(cy)}a{f(rx)},{f(ry)} 0 1,0 {f(2 * rx)},0"
            f"a{f(rx)},{f(ry)} 0 1,0 {f(-2 * rx)},0z")


def rect(x, y, w, h, rx):
    r = min(rx, w / 2, h / 2)
    if r <= 0:
        return f"M{f(x)},{f(y)}h{f(w)}v{f(h)}h{f(-w)}z"
    return (f"M{f(x + r)},{f(y)}h{f(w - 2 * r)}a{f(r)},{f(r)} 0 0 1 {f(r)},{f(r)}"
            f"v{f(h - 2 * r)}a{f(r)},{f(r)} 0 0 1 {f(-r)},{f(r)}"
            f"h{f(-(w - 2 * r))}a{f(r)},{f(r)} 0 0 1 {f(-r)},{f(-r)}"
            f"v{f(-(h - 2 * r))}a{f(r)},{f(r)} 0 0 1 {f(r)},{f(-r)}z")


def parse_svg(path: Path):
    """Gibt eine Liste (pathData, rotation, px, py) zurueck."""
    root = ET.parse(path).getroot()
    out = []
    for el in root:
        tag = el.tag.replace(NS, "")
        a = el.attrib
        rot = (0.0, 12.0, 12.0)
        m = re.match(r"rotate\(\s*([-\d.]+)[ ,]+([-\d.]+)[ ,]+([-\d.]+)\s*\)", a.get("transform", ""))
        if m:
            rot = tuple(float(v) for v in m.groups())
        if tag == "path":
            d = a["d"]
        elif tag == "circle":
            d = circle(float(a["cx"]), float(a["cy"]), float(a["r"]))
        elif tag == "ellipse":
            d = ellipse(float(a["cx"]), float(a["cy"]), float(a["rx"]), float(a["ry"]))
        elif tag == "rect":
            d = rect(float(a["x"]), float(a["y"]), float(a["width"]), float(a["height"]),
                     float(a.get("rx", 0)))
        else:
            sys.exit(f"{path}: nicht unterstuetztes Element <{tag}>")
        out.append((d, *rot))
    return out


def stroke_path(d, color):
    return (f'<path android:pathData="{d}" android:strokeColor="{color}" '
            f'android:strokeWidth="{STROKE_WIDTH}" android:strokeLineCap="round" '
            f'android:strokeLineJoin="round"/>')


def vector(shapes, color):
    body = []
    for d, rot, px, py in shapes:
        p = stroke_path(d, color)
        if rot:
            body.append(f'<group android:pivotX="{f(px)}" android:pivotY="{f(py)}" '
                        f'android:rotation="{f(rot)}">{p}</group>')
        else:
            body.append(p)
    return (f'<?xml version="1.0" encoding="utf-8"?>\n'
            f'<vector {ANDROID_NS} android:width="96dp" android:height="96dp" '
            f'android:viewportWidth="24" android:viewportHeight="24">\n'
            f'  <group android:pivotX="12" android:pivotY="12" android:scaleX="{SCALE}" android:scaleY="{SCALE}">\n    '
            + "\n    ".join(body) + "\n  </group>\n</vector>\n")


def main():
    for p in (RES / "drawable", RES / "xml", ASSETS):
        shutil.rmtree(p, ignore_errors=True)
        p.mkdir(parents=True)
    (RES / "values").mkdir(parents=True, exist_ok=True)

    drawable_lines = ['<?xml version="1.0" encoding="utf-8"?>', "<resources>", "  <version>1</version>"]
    names = []
    for key, title in APPS:
        files = sorted((ICONS / key).glob("*.svg"))
        if not files:
            continue
        drawable_lines.append(f'  <category title="{title}" />')
        for svg in files:
            base = f"{key}_{svg.stem}"
            if not re.fullmatch(r"[a-z0-9_]+", base):
                sys.exit(f"Ungueltiger Dateiname: {svg.name} (nur a-z, 0-9, _)")
            shapes = parse_svg(svg)
            (RES / "drawable" / f"{base}_black.xml").write_text(vector(shapes, "#FF000000"), encoding="utf-8")
            (RES / "drawable" / f"{base}_white.xml").write_text(vector(shapes, "#FFFFFFFF"), encoding="utf-8")
            drawable_lines.append(f'  <item drawable="{base}_black" />')
            drawable_lines.append(f'  <item drawable="{base}_white" />')
            names.append(base)
    drawable_lines.append("</resources>")
    drawable_xml = "\n".join(drawable_lines) + "\n"
    appfilter_xml = '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n</resources>\n'
    for folder in (RES / "xml", ASSETS):
        (folder / "drawable.xml").write_text(drawable_xml, encoding="utf-8")
        (folder / "appfilter.xml").write_text(appfilter_xml, encoding="utf-8")

    items = "\n".join(f"    <item>{n}</item>" for n in names)
    (RES / "values" / "icons.xml").write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
        f'  <string-array name="icon_names">\n{items}\n  </string-array>\n</resources>\n',
        encoding="utf-8")

    # App-Icon des Packs: Lifestyle-Ordner mit Herz, weiss auf dunklem Grund
    folder_icon = ICONS / "sammlung" / "02_ordner_herz.svg"
    shapes = parse_svg(folder_icon) if folder_icon.exists() else []
    inner = "".join(
        f'<path android:pathData="{d}" android:strokeColor="#FFFFFFFF" android:strokeWidth="{APP_ICON_STROKE}" '
        f'android:strokeLineCap="round" android:strokeLineJoin="round"/>' for d, *_ in shapes)
    (RES / "drawable" / "app_icon.xml").write_text(
        f'<?xml version="1.0" encoding="utf-8"?>\n'
        f'<vector {ANDROID_NS} android:width="96dp" android:height="96dp" '
        f'android:viewportWidth="24" android:viewportHeight="24">\n'
        f'  <path android:pathData="M6,0h12a6,6 0 0 1 6,6v12a6,6 0 0 1 -6,6h-12a6,6 0 0 1 -6,-6v-12a6,6 0 0 1 6,-6z" '
        f'android:fillColor="#FF1C1C1E"/>\n'
        f'  <group android:pivotX="12" android:pivotY="12" android:scaleX="0.62" android:scaleY="0.62">{inner}</group>\n'
        f'</vector>\n', encoding="utf-8")
    print(f"{len(names)} Icons -> {len(names) * 2} Drawables")


if __name__ == "__main__":
    main()
