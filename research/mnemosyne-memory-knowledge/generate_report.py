#!/usr/bin/env python3
"""Build report.md from the deep-research JSON results.

Reads outline.yaml (topic, item order, output_dir) and fields.yaml (field
categories), then writes a table of contents and per-item sections. Fields
whose value contains [uncertain], or that are listed in an item's
`uncertain` array, are left out of the body and named in a note instead.
"""

import json
import re
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
OUTLINE = yaml.safe_load((HERE / "outline.yaml").read_text())
FIELDS = yaml.safe_load((HERE / "fields.yaml").read_text())["fields"]
RESULTS = (HERE / OUTLINE.get("execution", {}).get("output_dir", "./results")).resolve()

TOC_FIELDS = [("evidence_strength", "Evidence")]

# fields.yaml category -> possible JSON keys (for nested JSON structures)
CATEGORY_MAPPING = {
    "basic": ["basic", "basic_info", "Basic Info"],
    "content": ["content", "Content"],
    "evidence": ["evidence", "Evidence"],
    "argument": ["argument", "Argument"],
    "site": ["site", "Site"],
}
CATEGORY_TITLES = {
    "basic": "Source",
    "content": "Content",
    "evidence": "Evidence",
    "argument": "Argument",
    "site": "Site",
}
INTERNAL = {"_source_file", "uncertain"}
NESTED_KEYS = {k for keys in CATEGORY_MAPPING.values() for k in keys}


def slugify(text):
    """Item name -> results file stem, matching how the files were named."""
    return re.sub(r"[^A-Za-z0-9_]", "", text.replace(" ", "_"))


def anchor(text):
    """GitHub-style heading anchor."""
    a = text.strip().lower()
    a = re.sub(r"[^\w\- ]", "", a)
    return a.replace(" ", "-")


def lookup(data, field, category):
    """Top level, then the category's mapped key, then any nested dict."""
    if field in data:
        return data[field]
    for key in CATEGORY_MAPPING.get(category, [category]):
        sub = data.get(key)
        if isinstance(sub, dict) and field in sub:
            return sub[field]
    for value in data.values():
        if isinstance(value, dict) and field in value:
            return value[field]
    return None


def is_uncertain(value):
    if value is None:
        return True
    if isinstance(value, str):
        return value.strip() == "" or "[uncertain]" in value
    if isinstance(value, (list, dict)):
        return "[uncertain]" in json.dumps(value, ensure_ascii=False)
    return False


def fmt(value):
    """Render a field value as markdown."""
    if isinstance(value, list):
        if value and all(isinstance(v, dict) for v in value):
            return "<br>".join(
                " | ".join(f"{k}: {fmt(v)}" for k, v in d.items()) for d in value
            )
        items = [fmt(v) for v in value]
        if sum(len(i) for i in items) <= 120:
            return ", ".join(items)
        return "\n" + "\n".join(f"- {i}" for i in items)
    if isinstance(value, dict):
        return "; ".join(f"{k}: {fmt(v)}" for k, v in value.items())
    text = str(value)
    if len(text) > 100:
        return "\n\n> " + text.replace("\n", "\n> ")
    return text


def short(value):
    """Text before the first bracket, semicolon or full stop, capped, for the TOC."""
    text = str(value)
    text = re.split(r"[(;.]", text, maxsplit=1)[0].strip().rstrip(",")
    if len(text) > 60:
        text = text[:57].rsplit(" ", 1)[0] + "..."
    return text[:1].upper() + text[1:]


def load_items():
    items = []
    seen = set()
    for item in OUTLINE["items"]:
        path = RESULTS / f"{slugify(item['name'])}.json"
        data = json.loads(path.read_text()) if path.exists() else None
        items.append((item["name"], data, path.name))
        seen.add(path.name)
    # Any result file not named in the outline is still reported.
    for path in sorted(RESULTS.glob("*.json")):
        if path.name not in seen:
            data = json.loads(path.read_text())
            items.append((data.get("name", path.stem), data, path.name))
    return items


def main():
    items = load_items()
    defined = {f["name"] for fields in FIELDS.values() for f in fields}
    out = [f"# Research report: {OUTLINE['topic']}", ""]
    if OUTLINE.get("context"):
        out += [OUTLINE["context"].strip(), ""]
    out += [
        "Fields marked uncertain by the researching agent are left out of each "
        "section and listed at its end. Every quote should be checked against "
        "the named source before it goes into an essay.",
        "",
        "## Contents",
        "",
    ]
    for i, (name, data, _) in enumerate(items, 1):
        line = f"{i}. [{name}](#{anchor(name)})"
        if data is None:
            line += " - no result file"
        else:
            unc = set(data.get("uncertain") or [])
            bits = []
            for field, label in TOC_FIELDS:
                v = lookup(data, field, "evidence")
                if field not in unc and not is_uncertain(v):
                    bits.append(f"{label}: {short(v)}")
            if bits:
                line += " - " + " | ".join(bits)
        out.append(line)
    out.append("")

    for name, data, filename in items:
        out += [f"## {name}", ""]
        if data is None:
            out += [f"No result file ({filename}).", ""]
            continue
        unc = list(data.get("uncertain") or [])
        skipped = []
        for category, fields in FIELDS.items():
            rows = []
            for f in fields:
                field = f["name"]
                if field == "name":
                    continue
                v = lookup(data, field, category)
                if field in unc or is_uncertain(v):
                    if v not in (None, ""):
                        skipped.append(field)
                    continue
                rows.append(f"**{field.replace('_', ' ').capitalize()}:** {fmt(v)}")
            if rows:
                out += [f"### {CATEGORY_TITLES.get(category, category)}", ""]
                for r in rows:
                    out += [r, ""]
        extra = {
            k: v
            for k, v in data.items()
            if k not in defined and k not in INTERNAL and k not in NESTED_KEYS
            and k not in unc and not is_uncertain(v)
        }
        if extra or unc or skipped:
            out += ["### Other info", ""]
            for k, v in extra.items():
                out += [f"**{k.replace('_', ' ').capitalize()}:** {fmt(v)}", ""]
            omitted = sorted(set(unc) | set(skipped))
            if omitted:
                out += ["**Left out as uncertain:**", ""]
                out += [f"- {u}" for u in omitted]
                out.append("")
        out += [f"*Source file: results/{filename}*", ""]

    (HERE / "report.md").write_text("\n".join(out))
    print(f"Wrote {HERE / 'report.md'} with {len(items)} items")


if __name__ == "__main__":
    main()
