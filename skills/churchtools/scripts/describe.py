"""Describe ChurchTools API endpoints from the cached OpenAPI spec.

Usage: python -I describe.py <path-or-regex> [METHOD] [--depth N]
Example: python -I describe.py /persons/{id} GET
"""
import json
import os
import re
import sys

SPEC = os.path.join(os.path.dirname(__file__), "..", "reference", "openapi.json")
METHODS = ("get", "post", "put", "patch", "delete")


def main():
    args = [a for a in sys.argv[1:]]
    depth = 3
    if "--depth" in args:
        i = args.index("--depth")
        depth = int(args[i + 1])
        del args[i:i + 2]
    if not args:
        print(__doc__)
        sys.exit(1)
    pattern = args[0]
    method = args[1].lower() if len(args) > 1 else None

    with open(SPEC, encoding="utf-8") as f:
        spec = json.load(f)
    comps = spec.get("components", {})

    def resolve(node):
        while isinstance(node, dict) and "$ref" in node:
            parts = node["$ref"].lstrip("#/").split("/")
            target = spec
            for p in parts:
                target = target.get(p, {})
            node = target
        return node

    def schema_str(s, d, indent=""):
        s = resolve(s)
        if not isinstance(s, dict):
            return str(s)
        for key in ("allOf", "oneOf", "anyOf"):
            if key in s:
                return f"{key}(" + " | ".join(schema_str(x, d, indent) for x in s[key]) + ")"
        t = s.get("type")
        if isinstance(t, list):
            t = "|".join(t)
        if t == "array":
            return "array<" + schema_str(s.get("items", {}), d, indent) + ">"
        if t == "object" or "properties" in s:
            props = s.get("properties", {})
            if d <= 0 or not props:
                return "object"
            req = set(s.get("required", []))
            lines = ["{"]
            for k, v in props.items():
                mark = "*" if k in req else ""
                lines.append(f"{indent}  {k}{mark}: {schema_str(v, d - 1, indent + '  ')}")
            lines.append(indent + "}")
            return "\n".join(lines)
        extra = ""
        if "enum" in s:
            extra = " enum" + json.dumps(s["enum"], ensure_ascii=False)[:200]
        if "format" in s:
            extra += f" ({s['format']})"
        return f"{t or 'any'}{extra}"

    if any(c in pattern for c in "^$.*+[]()|\\"):
        rx = re.compile(pattern)
    else:
        # Literal path: "/persons/{id}" also matches "/persons/{personId}"
        if not pattern.startswith("/"):
            pattern = "/" + pattern
        parts = re.split(r"\{[^}]*\}", pattern)
        rx = re.compile("^" + r"\{[^}]+\}".join(re.escape(p) for p in parts) + "$")
    found = 0
    for path, item in spec["paths"].items():
        if not rx.search(path):
            continue
        for m in METHODS:
            if m not in item or (method and m != method):
                continue
            found += 1
            op = item[m]
            print(f"=== {m.upper()} {path}  [{', '.join(op.get('tags', []))}]")
            if op.get("summary"):
                print("Summary:", op["summary"])
            if op.get("description"):
                print("Beschreibung:", op["description"].strip()[:1500])
            params = [resolve(p) for p in item.get("parameters", []) + op.get("parameters", [])]
            if params:
                print("Parameter:")
                for p in params:
                    req = " (Pflicht)" if p.get("required") else ""
                    desc = (p.get("description") or "").strip().replace("\n", " ")[:160]
                    print(f"  - {p.get('in')}:{p.get('name')}{req} {schema_str(p.get('schema', {}), 1)} {desc}")
            if "requestBody" in op:
                rb = resolve(op["requestBody"])
                for ct, c in rb.get("content", {}).items():
                    print(f"Request-Body ({ct}):")
                    print("  " + schema_str(c.get("schema", {}), depth, "  "))
            for code, r in op.get("responses", {}).items():
                if not str(code).startswith("2"):
                    continue
                r = resolve(r)
                for ct, c in r.get("content", {}).items():
                    print(f"Antwort {code} ({ct}):")
                    print("  " + schema_str(c.get("schema", {}), depth, "  "))
                    break
                else:
                    print(f"Antwort {code}: {r.get('description', '')}")
            print()
    if not found:
        print("Kein Endpoint gefunden fuer:", pattern, method or "")
        sys.exit(2)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
