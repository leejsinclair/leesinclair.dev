#!/usr/bin/env python3
"""Turn results/*.json into report.md, skipping uncertain values."""
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
OUTLINE = yaml.safe_load((ROOT / "outline.yaml").read_text())
FIELDS = yaml.safe_load((ROOT / "fields.yaml").read_text())["fields"]
RESULTS = (ROOT / OUTLINE.get("execution", {}).get("output_dir", "./results")).resolve()

CATEGORY_MAPPING = {
    "source": ["source", "Source", "source_info"],
    "content": ["content", "Content"],
    "accuracy": ["accuracy", "Accuracy"],
    "application": ["application", "Application"],
    "essay_use": ["essay_use", "Essay Use", "essay"],
}
CATEGORY_TITLES = {
    "source": "Source",
    "content": "Content",
    "accuracy": "Accuracy",
    "application": "Application",
    "essay_use": "Essay use",
}
TOC_FIELDS = [("access_status", "Access"), ("source_tier", "Tier"), ("item_type", "Type")]
INTERNAL = {"_source_file", "uncertain", "name"}
NESTED_KEYS = {k for keys in CATEGORY_MAPPING.values() for k in keys}
DEFINED = {f["name"] for fs in FIELDS.values() for f in fs}


def slugify(text):
    text = re.sub(r"[^\w\s-]", "", text.lower())
    return re.sub(r"[\s_]+", "-", text).strip("-")


def lookup(data, category, field):
    if field in data:
        return data[field]
    for key in CATEGORY_MAPPING.get(category, [category]):
        sub = data.get(key)
        if isinstance(sub, dict) and field in sub:
            return sub[field]
    for v in data.values():
        if isinstance(v, dict) and field in v:
            return v[field]
    return None


def has_uncertain(value):
    return "[uncertain]" in json.dumps(value, ensure_ascii=False)


def skip(name, value, uncertain):
    return value is None or value == "" or value == [] or name in uncertain or has_uncertain(value)


def fmt(value):
    if isinstance(value, dict):
        return "<br>".join(f"**{k}**: {fmt(v)}" for k, v in value.items())
    if isinstance(value, list):
        if all(isinstance(v, dict) for v in value):
            return "<br>".join(" | ".join(f"{k}: {fmt(x)}" for k, x in v.items()) for v in value)
        items = [fmt(v) for v in value]
        if sum(len(i) for i in items) < 120:
            return ", ".join(items)
        return "<br>".join(f"- {i}" for i in items)
    return str(value).replace("\n", "<br>")


def short(value):
    s = str(value)
    s = re.split(r"[;(:]|\.\s+(?=[A-Z])", s)[0].strip().rstrip(".,")
    return s if len(s) <= 60 else s[:57].rstrip() + "..."


def key(text):
    return re.sub(r"[^a-z0-9]", "", text.lower())[:30]


def access_label(value):
    """Reduce the free-text access_status to a plain label, judged on its
    first sentence, which describes the item's main source."""
    first = re.split(r"\.\s+(?=[A-Z])|;", str(value))[0].lower()
    # The first clause may name its source ("German 1980 edition: search
    # snippets only"), so look for these phrases anywhere in it.
    if "abstract only" in first:
        return "Abstract only"
    if "snippet" in first and "read in full" not in first:
        return "Search snippets only"
    gaps = ("not opened", "abstract only", "snippet", "partly read", "relevant",
            "publisher page", "summarised fetch", "short excerpts")
    if "read in full" in first and not any(g in first for g in gaps):
        return "Read in full"
    return "Partly read"


def item_name(data, path, names):
    if data.get("name"):
        return str(data["name"])
    stem = path.stem.replace("_", " ")
    for n in names:
        if key(n) == key(stem):
            return n
    return stem


def main():
    names = [i["name"] for i in OUTLINE["items"]]
    order = {key(n): i for i, n in enumerate(names)}
    items = []
    for path in sorted(RESULTS.glob("*.json")):
        data = json.loads(path.read_text())
        name = item_name(data, path, names)
        items.append((order.get(key(name), 999), name, data))
    items.sort(key=lambda t: (t[0], t[1]))

    out = [f"# Research report: {OUTLINE['topic']}", ""]
    out += [f"{len(items)} items. Values marked uncertain by the research agents are left out; each item lists the fields it left out at the end.", ""]
    out += ["## Contents", ""]
    used = {}
    anchors = []
    for n, (_, name, data) in enumerate(items, 1):
        a = slugify(name)
        used[a] = used.get(a, -1) + 1
        if used[a]:
            a = f"{a}-{used[a]}"
        anchors.append(a)
        unc = set(data.get("uncertain", []))
        parts = []
        for field, label in TOC_FIELDS:
            v = lookup(data, "source", field)
            if not skip(field, v, unc):
                text = access_label(v) if field == "access_status" else short(v)
                parts.append(f"{label}: {text}")
        out.append(f"{n}. [{name}](#{a})" + (f" - {' | '.join(parts)}" if parts else ""))
    out.append("")

    for n, ((_, name, data), a) in enumerate(zip(items, anchors), 1):
        unc = set(data.get("uncertain", []))
        out += [f'<a id="{a}"></a>', f"## {n}. {name}", ""]
        for cat, fields in FIELDS.items():
            rows = []
            for f in fields:
                v = lookup(data, cat, f["name"])
                if skip(f["name"], v, unc):
                    continue
                rows.append(f"**{f['name']}**\n\n{fmt(v)}\n")
            if rows:
                out += [f"### {CATEGORY_TITLES.get(cat, cat)}", ""] + rows
        extra = {k: v for k, v in data.items()
                 if k not in DEFINED and k not in INTERNAL and k not in NESTED_KEYS
                 and not skip(k, v, unc)}
        if extra:
            out += ["### Other info", ""]
            out += [f"**{k}**\n\n{fmt(v)}\n" for k, v in extra.items()]
        if unc:
            out += ["### Left out as uncertain", ""] + [f"- {u}" for u in sorted(unc)] + [""]
    (ROOT / "report.md").write_text("\n".join(out))
    print(f"Wrote {ROOT / 'report.md'} ({len(items)} items)")


if __name__ == "__main__":
    main()
