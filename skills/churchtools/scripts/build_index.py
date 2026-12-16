"""Rebuild reference/endpoints.md from reference/openapi.json."""
import collections
import json
import os
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..", "reference")
METHODS = ("get", "post", "put", "patch", "delete")


def main():
    with open(os.path.join(ROOT, "openapi.json"), encoding="utf-8") as f:
        d = json.load(f)
    comp = d.get("components", {}).get("parameters", {})

    def par(p):
        if "$ref" in p:
            p = comp.get(p["$ref"].split("/")[-1], {})
        return p

    by = collections.defaultdict(list)
    for path, item in d["paths"].items():
        common = [par(x) for x in item.get("parameters", [])]
        for m in METHODS:
            if m not in item:
                continue
            o = item[m]
            tag = (o.get("tags") or ["-"])[0]
            ps = common + [par(x) for x in o.get("parameters", [])]
            q = [x.get("name", "?") + ("*" if x.get("required") else "") for x in ps if x.get("in") == "query"]
            body = " [body]" if "requestBody" in o else ""
            s = (o.get("summary") or "").strip().replace("\n", " ")
            line = f"- `{m.upper()} {path}`" + (f" ?{','.join(q)}" if q else "") + body + (f" — {s}" if s else "")
            if o.get("deprecated"):
                line += " (deprecated)"
            by[tag].append(line)

    version = sys.argv[1] if len(sys.argv) > 1 else "unbekannt"
    out = [
        "# ChurchTools API – Endpoint-Index",
        "",
        f"Generiert aus OpenAPI {d.get('openapi')} von elkw1608.krz.tools (ChurchTools {version}). "
        "Basis-URL: `https://elkw1608.krz.tools/api`.",
        "`*` = Pflicht-Query-Parameter, `[body]` = JSON-Request-Body. Details: `ct.ps1 describe <pfad> [METHOD]`.",
        "",
        "## Bereiche",
        "",
    ]
    tags = sorted(by, key=lambda t: (t == "Hidden", t.lower()))
    out += [f"- {t} ({len(by[t])})" for t in tags] + [""]
    for t in tags:
        out += [f"## {t}", ""]
        out += sorted(by[t], key=lambda l: l.split("`")[1].split(" ", 1)[1])
        out.append("")
    with open(os.path.join(ROOT, "endpoints.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print(f"endpoints.md neu erzeugt ({sum(len(v) for v in by.values())} Operationen)")


if __name__ == "__main__":
    main()
