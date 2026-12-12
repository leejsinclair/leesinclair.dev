#!/usr/bin/env python3
"""Turn results/*.json into report.md, skipping uncertain values."""
import json
import re
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
OUTLINE = yaml.safe_load((HERE / "outline.yaml").read_text())
FIELDS = yaml.safe_load((HERE / "fields.yaml").read_text())["fields"]
RESULTS = HERE / OUTLINE.get("execution", {}).get("output_dir", "./results")
TOC_FIELDS = ["evidence_type", "evidence_domain", "knowledge_layer"]

CATEGORY_MAPPING = {
    "basic": ["basic", "basic_info", "Basic Info"],
    "evidence": ["evidence", "Evidence"],
    "practice": ["practice", "Practice"],
    "essay": ["essay", "Essay"],
}
INTERNAL = {"_source_file", "uncertain"} | {k for v in CATEGORY_MAPPING.values() for k in v}


def is_uncertain(value):
    if value is None:
        return True
    if isinstance(value, str):
        return not value.strip() or "[uncertain]" in value
    if isinstance(value, (list, dict)):
        return "[uncertain]" in json.dumps(value) or not value
    return False


def lookup(data, category, field):
    if field in data:
        return data[field]
    for key in CATEGORY_MAPPING.get(category, [category]):
        if isinstance(data.get(key), dict) and field in data[key]:
            return data[key][field]
    for v in data.values():
        if isinstance(v, dict) and field in v:
            return v[field]
    return None


def fmt(value):
    if isinstance(value, list):
        if value and all(isinstance(x, dict) for x in value):
            return "\n".join("- " + " | ".join(f"{k}: {v}" for k, v in x.items()) for x in value)
        items = [fmt(x) for x in value]
        if sum(len(i) for i in items) < 120:
            return ", ".join(items)
        return "\n".join(f"- {i}" for i in items)
    if isinstance(value, dict):
        return "\n".join(f"- {k}: {fmt(v)}" for k, v in value.items())
    return str(value)


def anchor(name):
    return re.sub(r"[^a-z0-9 -]", "", name.lower()).strip().replace(" ", "-")


def short(value, limit=60):
    text = fmt(value).replace("\n", " ")
    return text if len(text) <= limit else text[: limit - 3].rstrip() + "..."


def main():
    order = [i["name"] for i in OUTLINE["items"]]
    records = []
    for path in RESULTS.glob("*.json"):
        data = json.loads(path.read_text())
        data["_source_file"] = path.name
        records.append(data)
    records.sort(key=lambda d: order.index(d["name"]) if d.get("name") in order else 99)

    out = [f"# {OUTLINE['topic']}", "", f"Items: {len(records)}. Values marked [uncertain] are omitted.", "", "## Contents", ""]
    for n, d in enumerate(records, 1):
        uncertain = set(d.get("uncertain") or [])
        bits = []
        for f in TOC_FIELDS:
            v = lookup(d, "", f)
            if f not in uncertain and not is_uncertain(v):
                bits.append(f"{f.replace('_', ' ').capitalize()}: {short(v)}")
        tail = (" - " + " | ".join(bits)) if bits else ""
        out.append(f"{n}. [{d['name']}](#{anchor(d['name'])}){tail}")
    out.append("")

    defined = {f["name"] for fields in FIELDS.values() for f in fields}
    for d in records:
        uncertain = set(d.get("uncertain") or [])
        out += [f"## {d['name']}", ""]
        for category, fields in FIELDS.items():
            lines = []
            for f in fields:
                name = f["name"]
                if name == "name":
                    continue
                v = lookup(d, category, name)
                if name in uncertain or is_uncertain(v):
                    continue
                lines += [f"**{name.replace('_', ' ').capitalize()}**", "", fmt(v), ""]
            if lines:
                out += [f"### {category.capitalize()}", ""] + lines
        extra = {k: v for k, v in d.items() if k not in defined and k not in INTERNAL}
        if extra:
            out += ["### Other info", ""]
            for k, v in extra.items():
                if not is_uncertain(v):
                    out += [f"**{k}**", "", fmt(v), ""]
        if uncertain:
            out += ["### Uncertain fields (omitted)", ""] + [f"- {u}" for u in sorted(uncertain)] + [""]

    (HERE / "report.md").write_text("\n".join(out))


if __name__ == "__main__":
    main()
