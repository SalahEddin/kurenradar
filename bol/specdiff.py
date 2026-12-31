"""Compare two OpenAPI specs (JSON) for one path prefix and print the changes as Markdown.

Usage: python3 specdiff.py OLD.json NEW.json /retailer/offers

Get bol's published specs:
  curl -o v10.json "https://api.bol.com/retailer/public/apispec/Retailer%20API%20-%20v10"
  curl -o offers-v11.yaml https://api.bol.com/registry/api-definitions/offers/offers-v11.yaml
  ruby -ryaml -rjson -rdate -e 'puts JSON.generate(YAML.load(File.read(ARGV[0])))' offers-v11.yaml > offers-v11.json
"""
import json
import sys

METHODS = ("get", "post", "put", "patch", "delete")


def resolve(doc, node, seen=()):
    while isinstance(node, dict) and "$ref" in node:
        ref = node["$ref"]
        if not ref.startswith("#"):          # a shared file outside this spec
            return {"type": "see " + ref.split("/")[-1]}
        if ref in seen:
            return {}
        seen += (ref,)
        node = doc
        for key in ref.lstrip("#/").split("/"):
            node = node[key]
    return node


def fields(doc, schema, path="", depth=0):
    """Flatten a schema to {field path: (type, allowed values, required)}."""
    schema, out = resolve(doc, schema), {}
    if not isinstance(schema, dict) or depth > 7:
        return out
    for key in ("allOf", "oneOf", "anyOf"):
        for option in schema.get(key, []):
            out.update(fields(doc, option, path, depth + 1))
    if "items" in schema:
        out.update(fields(doc, schema["items"], path + "[]", depth + 1))
    for name, value in schema.get("properties", {}).items():
        full, target = f"{path}.{name}".lstrip("."), resolve(doc, value)
        out[full] = (target.get("type"), tuple(target.get("enum", [])), name in schema.get("required", []))
        out.update(fields(doc, value, full, depth + 1))
    return out


def operations(doc, prefix):
    ops = {}
    for path, item in doc["paths"].items():
        if not path.startswith(prefix):
            continue
        for method in METHODS:
            if method not in item:
                continue
            op = item[method]
            body, answer, codes = {}, {}, []
            for content in op.get("requestBody", {}).get("content", {}).values():
                body.update(fields(doc, content.get("schema", {})))
            for code, response in op["responses"].items():
                codes.append(code)
                if code.startswith("2"):
                    for content in resolve(doc, response).get("content", {}).values():
                        answer.update(fields(doc, content.get("schema", {})))
            ops[f"{method.upper()} {path}"] = dict(request=body, response=answer, codes=sorted(codes))
    return ops


def describe(spec):
    kind, values, required = spec
    text = kind or "object"
    if values:
        text += ": " + ", ".join(values)
    return text + (", required" if required else "")


def main(old_file, new_file, prefix):
    old, new = (operations(json.load(open(f)), prefix) for f in (old_file, new_file))
    print("## Calls that disappear\n")
    print("\n".join(f"- `{op}`" for op in sorted(set(old) - set(new))) or "None")
    print("\n## New calls\n")
    print("\n".join(f"- `{op}`" for op in sorted(set(new) - set(old))) or "None")
    for op in sorted(set(old) & set(new)):
        print(f"\n## `{op}`\n\nAnswers: {', '.join(old[op]['codes'])} → {', '.join(new[op]['codes'])}")
        for part in ("request", "response"):
            a, b = old[op][part], new[op][part]
            rows = [("removed", f, describe(a[f])) for f in sorted(set(a) - set(b))]
            rows += [("added", f, describe(b[f])) for f in sorted(set(b) - set(a))]
            rows += [("changed", f, f"{describe(a[f])} → {describe(b[f])}")
                     for f in sorted(set(a) & set(b)) if a[f] != b[f]]
            if rows:
                print(f"\n| {part.capitalize()} | Field | Details |\n|---|---|---|")
                print("\n".join(f"| {kind} | `{field}` | {text} |" for kind, field, text in rows))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
