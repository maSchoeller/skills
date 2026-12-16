#!/usr/bin/env python3
"""ELKW-Farbwelten erzeugen. Eine Farbwelt = EINE Farbe (Schmuckfarbe 01–15 oder Violett) + neutrales Grau.

Beispiele:
  python make-farbwelt.py --write-presets        # alle Farbwelten in elkw-tokens.css und farbwelten.json schreiben
  python make-farbwelt.py 08                     # CSS-Block für 08 Dunkelgrün ausgeben
  python make-farbwelt.py "#7AB51D" --name eigen # eigene Farbe (Styleguide erlaubt andere Schmuckfarben)

Regeln (references/farbwelt.md):
  Kräftige Farbe (weiße Schrift erreicht 4,5:1 mit höchstens 10 % Abdunklung): trägt Navigationsleiste, Fuß, Buttons, Links.
  Helle Farbe: Navigationsleiste, Fuß, Buttons, Links in Dunkelgrau; die Farbe färbt Band, Akzente, Datumsblock.
  Strukturflächen (Panels, Reiter, Tabellen, Auswahl) sind in jeder Farbwelt neutral grau.
  Band (contrast): 60-%-Stufe, sonst 40 %; erreicht die Trägerfarbe darauf keine 3:1, wird die Band-Überschrift schwarz.
  Violett: Dunkelviolett trägt, Violett für Buttons/Links (Vollton), Flächen aus Dunkelviolett-Abstufungen (Violett selbst nie abstufen).
"""
import argparse
import json
import os
import re
import sys

SCHMUCK = {
    "01": ("Dunkelblau", "#29447B"), "02": ("Taubenblau", "#707AA0"), "03": ("Hellblau", "#5EB3D2"),
    "04": ("Graublau", "#6290B1"), "05": ("Pastellviolett", "#988FA0"), "06": ("Gelbgrün", "#C9D229"),
    "07": ("Hellgrün", "#A3B37A"), "08": ("Dunkelgrün", "#518471"), "09": ("Blaugrün", "#318294"),
    "10": ("Türkis", "#298FA5"), "11": ("Gelb", "#F5D403"), "12": ("Orange", "#DC9018"),
    "13": ("Apricot", "#CB957D"), "14": ("Rot", "#B61231"), "15": ("Dunkelrot", "#9C2049"),
}
STYLEGUIDE_SCHWARZ = {"05", "06", "11", "13"}   # Styleguide: Schrift schwarz auf dem Vollton
DGRAU, DVIOLETT, VIOLETT = "#474F60", "#591855", "#8D197C"
STANDARD = "01"


def rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"Keine HEX-Farbe: {h}")
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def hexs(c):
    return "#" + "".join(f"{max(0, min(255, round(v))):02X}" for v in c)


def tint(h, p):
    return hexs([255 - (255 - c) * p / 100 for c in rgb(h)])


def shade(h, a):
    return hexs([c * (1 - a) for c in rgb(h)])


def lum(h):
    def f(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (f(c) for c in rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def band(carrier, base):
    for p in (60, 40):
        c = tint(base, p)
        if ratio(carrier, c) >= 3.0 and ratio("#000000", c) >= 4.5:
            return c, p, carrier
    return tint(base, 60), 60, "#000000"


def build(key, hexval=None, name=None):
    if key == "violett":
        label, base = "Violett (Hausfarbe)", DVIOLETT
        carrier, action, akzent, art, abd = DVIOLETT, VIOLETT, VIOLETT, "violett", 0
        tints_of = DVIOLETT
        on_akzent = "#FFFFFF"
    else:
        if hexval:
            label, akzent, nr = name or "eigene Farbe", hexval, None
        else:
            label, akzent, nr = SCHMUCK[key][0], SCHMUCK[key][1], key
            label = f"{key} {label}"
        a = 0.0
        while ratio("#FFFFFF", shade(akzent, a)) < 4.5:
            a += 0.01
        if a <= 0.10 + 1e-9:
            carrier, art, abd = shade(akzent, a), "kräftig", round(a * 100)
        else:
            carrier, art, abd = DGRAU, "hell", None
        action, tints_of = carrier, akzent
        on_akzent = "#000000" if (nr in STYLEGUIDE_SCHWARZ or ratio("#FFFFFF", akzent) < 3.0) else "#FFFFFF"
    contrast, stufe, band_title = band(carrier, tints_of)
    t = {
        "name": key if not hexval else (name or "eigen"), "label": label, "art": art, "abdunkelung": abd,
        "primary": carrier, "action": action, "akzent": akzent,
        "akzent-80": tint(tints_of, 80), "akzent-60": tint(tints_of, 60),
        "akzent-40": tint(tints_of, 40), "akzent-20": tint(tints_of, 20), "akzent-10": tint(tints_of, 10),
        "contrast": contrast, "contrast-stufe": stufe, "band-title": band_title,
        "on-primary": "#FFFFFF", "on-action": "#FFFFFF", "on-akzent": on_akzent,
        "on-contrast": "#000000",
    }
    checks = {
        "Weiß auf primary (Navigationsleiste, Fuß)": ratio("#FFFFFF", carrier),
        "Weiß auf action (Button)": ratio("#FFFFFF", action),
        "action auf Weiß (Link)": ratio(action, "#FFFFFF"),
        "action auf Grau hell #D8DBDE (Panel-Titel, groß)": ratio(action, "#D8DBDE"),
        "Band-Überschrift auf contrast (groß)": ratio(band_title, contrast),
        "Schwarz auf contrast": ratio("#000000", contrast),
        "Schrift auf akzent (Datumsblock, groß)": ratio(on_akzent, akzent),
    }
    t["checks"] = {k: round(v, 2) for k, v in checks.items()}
    t["warnings"] = [f"{k}: {v:.2f}:1" for k, v in checks.items() if v < (3.0 if "groß" in k else 4.5)]
    return t


KEYS = ["primary", "action", "akzent", "akzent-80", "akzent-60", "akzent-40", "akzent-20", "akzent-10",
        "contrast", "band-title", "on-primary", "on-action", "on-akzent", "on-contrast"]


def css(t, selector=None):
    sel = selector or f'[data-farbwelt="{t["name"]}"]'
    body = "\n".join(f"  --elkw-{k}: {t[k]};" for k in KEYS)
    return f"/* {t['label']} – {t['art']}, Band {t['contrast-stufe']} % */\n{sel} {{\n{body}\n}}"


def all_presets():
    out = {k: build(k) for k in SCHMUCK}
    out["violett"] = build("violett")
    return out


def write_presets(skill):
    allp = all_presets()
    with open(os.path.join(skill, "assets", "farbwelten.json"), "w", encoding="utf-8") as f:
        json.dump({"standard": STANDARD, "farbwelten": allp}, f, ensure_ascii=False, indent=2)
    p = os.path.join(skill, "assets", "elkw-tokens.css")
    s = open(p, encoding="utf-8").read()
    blocks = [css(allp[STANDARD], ":root")] + [css(t) for t in allp.values()]
    gen = ("/* BEGIN FARBWELTEN (generiert von scripts/make-farbwelt.py --write-presets) */\n"
           + "\n\n".join(blocks) + "\n/* END FARBWELTEN */")
    s = re.sub(r"/\* BEGIN FARBWELTEN.*?/\* END FARBWELTEN \*/", lambda m: gen, s, flags=re.S)
    open(p, "w", encoding="utf-8").write(s)
    for t in allp.values():
        print(f"{'OK ' if not t['warnings'] else 'WARN'} {t['label']:<22} {t['art']:<8} primary {t['primary']} "
              f"Band {t['contrast']} ({t['contrast-stufe']} %, Titel {t['band-title']})  {'; '.join(t['warnings'])}")


WPF_KEYS = [("primary", "ElkwPrimaryColor"), ("action", "ElkwActionColor"), ("akzent", "ElkwAkzentColor"),
            ("akzent-80", "ElkwAkzent80Color"), ("akzent-60", "ElkwAkzent60Color"), ("akzent-40", "ElkwAkzent40Color"),
            ("akzent-20", "ElkwAkzent20Color"), ("akzent-10", "ElkwAkzent10Color"), ("contrast", "ElkwContrastColor"),
            ("band-title", "ElkwBandTitleColor"), ("on-primary", "ElkwOnPrimaryColor"), ("on-action", "ElkwOnActionColor"),
            ("on-akzent", "ElkwOnAkzentColor"), ("on-contrast", "ElkwOnContrastColor")]
WPF_FIXED = [("ElkwLightColor", "#D8DBDE"), ("ElkwNeutral10Color", "#EDEDEF"), ("ElkwNeutral40Color", "#B5B9BF"),
             ("ElkwNeutral60Color", "#9195A0"), ("ElkwDarkColor", "#474F60"), ("ElkwStatusFehlerColor", "#B61231"),
             ("ElkwStatusWarnungColor", "#DC9018"), ("ElkwStatusErfolgColor", "#518471")]


def xaml(t):
    nl = "\n"
    rows = nl.join(f'  <Color x:Key="{k}">{t[n]}</Color>' for n, k in WPF_KEYS)
    fixed = nl.join(f'  <Color x:Key="{k}">{v}</Color>' for k, v in WPF_FIXED)
    return (f"<!-- Farbwelt {t['label']} ({t['art']}) - generiert von scripts/make-farbwelt.py (Schalter write-wpf).{nl}"
            f"     Wechsel zur Laufzeit: dieses Dictionary in Application.Resources.MergedDictionaries[0] ersetzen. -->{nl}"
            f'<ResourceDictionary xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"{nl}'
            f'                    xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml">{nl}'
            f"{rows}{nl}{nl}  <!-- Fest in jeder Farbwelt -->{nl}{fixed}{nl}</ResourceDictionary>{nl}")


def write_wpf(skill):
    d = os.path.join(skill, "assets", "wpf", "Themes", "Farbwelten")
    os.makedirs(d, exist_ok=True)
    for t in all_presets().values():
        with open(os.path.join(d, f"Elkw.Farbwelt.{t['name']}.xaml"), "w", encoding="utf-8") as f:
            f.write(xaml(t))
    print("WPF-Farbwelten:", len(os.listdir(d)))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("farbe", nargs="?", help="01–15, violett oder HEX")
    ap.add_argument("--name", help="Name für data-farbwelt bei eigener Farbe")
    ap.add_argument("--root", action="store_true", help="als :root-Block ausgeben")
    ap.add_argument("--format", choices=["css", "json"], default="css")
    ap.add_argument("--write-presets", action="store_true")
    ap.add_argument("--write-wpf", action="store_true", help="WPF-Farbwelt-Dictionaries nach assets/wpf/Themes/Farbwelten schreiben")
    a = ap.parse_args()
    skill = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if a.write_presets or a.write_wpf:
        if a.write_presets:
            write_presets(skill)
        if a.write_wpf:
            write_wpf(skill)
        return
    if not a.farbe:
        ap.error("Farbe angeben (01–15, violett, HEX) oder --write-presets")
    v = a.farbe.strip().lower()
    if v == "violett":
        t = build("violett")
    elif re.fullmatch(r"\d{1,2}", v):
        t = build(v.zfill(2))
    else:
        t = build("eigen", hexs(rgb(v)), a.name)
        t["name"] = a.name or "eigen"
    if a.format == "json":
        print(json.dumps(t, ensure_ascii=False, indent=2))
        return
    print(css(t, ":root" if a.root else None))
    for k, val in t["checks"].items():
        print(f"/* {k}: {val}:1 */")
    for w in t["warnings"]:
        print(f"/* WARNUNG: {w} */")


if __name__ == "__main__":
    main()
