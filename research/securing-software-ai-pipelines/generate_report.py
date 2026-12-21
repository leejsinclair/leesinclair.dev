#!/usr/bin/env python3
"""Build report.md from the deep-research JSON results.

Reads outline.yaml (topic, item order, categories, skipped items) and fields.yaml
(field categories), then writes a table of contents and one section per item.
Values marked [uncertain], fields listed in an item's `uncertain` array, and empty
values are left out.
"""

import json
import re
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
OUTLINE = yaml.safe_load((HERE / "outline.yaml").read_text(encoding="utf-8"))
FIELDS = yaml.safe_load((HERE / "fields.yaml").read_text(encoding="utf-8"))["fields"]
OUTPUT_DIR = (HERE.parent / OUTLINE["execution"]["output_dir"]).resolve()
if not OUTPUT_DIR.is_dir():
    OUTPUT_DIR = HERE / "results"

# fields.yaml category key -> possible JSON keys for nested results
CATEGORY_MAPPING = {
    "basic_info": ["basic_info", "Basic Info", "basic"],
    "how_it_works": ["how_it_works", "How It Works", "mechanism_info"],
    "security_effect": ["security_effect", "Security Effect"],
    "delivery_impact": ["delivery_impact", "Delivery Impact"],
    "risks_and_limits": ["risks_and_limits", "Risks and Limits", "risks"],
    "evidence_quality": ["evidence_quality", "Evidence Quality", "evidence"],
    "framing": ["framing", "Framing"],
    "patching_and_remediation": ["patching_and_remediation", "Patching and Remediation", "patching"],
    "sources": ["sources", "Sources"],
}
CATEGORY_TITLES = {k: k.replace("_", " ").capitalize() for k in FIELDS}
CATEGORY_TITLES.update({"patching_and_remediation": "Patching and remediation"})
NESTED_KEYS = {k for keys in CATEGORY_MAPPING.values() for k in keys}
INTERNAL = {"_source_file", "uncertain"}


def slugify(name: str) -> str:
    """Same rule research-deep used for file names: spaces to _, drop special chars."""
    return re.sub(r"[^A-Za-z0-9_]", "", name.replace(" ", "_"))


def anchor(text: str) -> str:
    a = re.sub(r"[^\w\- ]", "", text.lower()).strip()
    return re.sub(r"\s+", "-", a)


def is_uncertain(value) -> bool:
    return "[uncertain]" in json.dumps(value, ensure_ascii=False)


def is_empty(value) -> bool:
    return value is None or (isinstance(value, (str, list, dict)) and len(value) == 0)


def lookup(data: dict, field: str, category: str):
    if field in data:
        return data[field]
    for key in CATEGORY_MAPPING.get(category, [category]):
        sub = data.get(key)
        if isinstance(sub, dict) and field in sub:
            return sub[field]
    for sub in data.values():
        if isinstance(sub, dict) and field in sub:
            return sub[field]
    return None


def fmt_scalar(value) -> str:
    text = str(value).strip()
    if len(text) > 100:
        return text.replace("\n", "<br>")
    return text


def fmt(value, depth: int = 0) -> str:
    if isinstance(value, dict):
        parts = [f"**{k}**: {fmt(v, depth + 1)}" for k, v in value.items() if not is_empty(v)]
        return "<br>".join(parts) if depth == 0 else "; ".join(parts)
    if isinstance(value, list):
        if all(isinstance(v, dict) for v in value):
            return "<br>".join(
                " | ".join(f"{k}: {fmt(v, depth + 1)}" for k, v in d.items() if not is_empty(v))
                for d in value
            )
        items = [fmt(v, depth + 1) for v in value if not is_empty(v)]
        if sum(len(i) for i in items) <= 120 and all(len(i) < 40 for i in items):
            return ", ".join(items)
        return "<br>".join(f"- {i}" for i in items)
    return fmt_scalar(value)


def short(value, limit: int = 80) -> str:
    text = str(value).strip()
    while re.search(r"\([^()]*\)", text):  # drop bracketed asides, innermost first
        text = re.sub(r"\s*\([^()]*\)", "", text)
    text = text.replace("; ", ", ")  # some results list layers with semicolons
    text = re.split(r"[.:]\s", text + " ", maxsplit=1)[0].strip().rstrip(".")
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def load_results():
    files = {p.stem: p for p in OUTPUT_DIR.glob("*.json")}
    ordered = []
    for item in OUTLINE["items"]:
        if "skipped" in item:
            files.pop(slugify(item["name"]), None)  # keep dropped research out of the report
            continue
        path = files.pop(slugify(item["name"]), None)
        if path is None:
            print(f"[WARN] no result for outline item: {item['name']}")
            continue
        ordered.append((item, json.loads(path.read_text(encoding="utf-8"))))
    for stem, path in sorted(files.items()):  # results not in the outline
        print(f"[WARN] result not in outline, appended: {stem}")
        ordered.append(({"name": stem.replace("_", " "), "category": ""},
                        json.loads(path.read_text(encoding="utf-8"))))
    return ordered


def main():
    results = load_results()
    defined = {f["name"] for fl in FIELDS.values() for f in fl}
    skipped = [i["name"] for i in OUTLINE["items"] if "skipped" in i]
    out = [f"# {OUTLINE['topic']}", ""]
    angle = OUTLINE.get("angle")
    if angle:
        out += [" ".join(angle.split()), ""]
    out += [
        f"{len(results)} items researched. Field values the research agents marked "
        "uncertain are left out of this report; see each result JSON for them.",
        "",
        "## Contents",
        "",
    ]
    names = []
    for n, (item, data) in enumerate(results, 1):
        title = item["name"]
        names.append(title)
        bits = []
        if item.get("category"):
            bits.append(f"Category: {item['category']}")
        layer = data.get("stack_layer")
        if layer and not is_uncertain(layer) and "stack_layer" not in data.get("uncertain", []):
            bits.append(f"Layer: {short(layer)}")
        suffix = (" - " + " | ".join(bits)) if bits else ""
        out.append(f"{n}. [{title}](#{anchor(f'{n} {title}')}){suffix}")
    if skipped:
        out += ["", "Skipped (dropped from scope): " + "; ".join(skipped) + "."]
    out.append("")

    for n, (item, data) in enumerate(results, 1):
        uncertain = set(data.get("uncertain", []) or [])
        out += [f"## {n}. {item['name']}", ""]
        if item.get("description"):
            out += [f"> Brief: {' '.join(str(item['description']).split())}", ""]
        for cat, field_list in FIELDS.items():
            rows = []
            for f in field_list:
                name = f["name"]
                value = lookup(data, name, cat)
                if name in uncertain or is_empty(value) or is_uncertain(value):
                    continue
                rows.append(f"**{name.replace('_', ' ').capitalize()}**<br>{fmt(value)}")
            if rows:
                out += [f"### {CATEGORY_TITLES[cat]}", ""]
                out += [r + "\n" for r in rows]
        extra = {
            k: v for k, v in data.items()
            if k not in defined and k not in INTERNAL and k not in NESTED_KEYS
            and not is_empty(v) and not is_uncertain(v)
        }
        if extra:
            out += ["### Other info", ""]
            out += [f"**{k}**<br>{fmt(v)}\n" for k, v in extra.items()]
        if uncertain:
            out += ["### Fields left out as uncertain", ""]
            out += [f"- {u}" for u in sorted(uncertain)]
            out.append("")

    (HERE / "report.md").write_text("\n".join(out), encoding="utf-8")
    print(f"Wrote {HERE / 'report.md'} ({len(results)} items)")


if __name__ == "__main__":
    main()
