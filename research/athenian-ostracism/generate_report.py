"""Build report.md from results/*.json, in outline order."""
import json
import re
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"
INTERNAL = {"uncertain", "_source_file", "category", "id"}
CATEGORY_TITLES = {
    "basic_info": "Basics",
    "substance": "What happened",
    "evidence": "Evidence",
    "test_of_the_question": "Shield or weapon?",
    "debate": "Debate",
    "essay_use": "Essay use",
    "sources": "Sources",
}
SLUGS = [
    "origins", "how-it-worked", "first-targets", "aristides", "recall-and-residence",
    "themistocles", "surviving-sherds", "cimon", "thucydides-son-of-melesias", "damon",
    "hyperbolus", "kept-in-law", "purpose-debate", "ancient-verdicts", "outside-athens",
    "full-tally",
]


def find(data, name, category):
    if name in data:
        return data[name]
    nested = data.get(category)
    if isinstance(nested, dict) and name in nested:
        return nested[name]
    for value in data.values():
        if isinstance(value, dict) and name in value:
            return value[name]
    return None


def is_uncertain(name, value, data):
    return name in data.get("uncertain", []) or "[uncertain]" in json.dumps(value)


def label(key):
    return str(key).replace("_", " ")


def inline(value):
    if isinstance(value, dict):
        return " | ".join(f"{label(k)}: {inline(v)}" for k, v in value.items())
    if isinstance(value, list):
        return "; ".join(inline(v) for v in value)
    return re.sub(r"\s*\n\s*", " ", str(value)).strip()


def block(value):
    if isinstance(value, list):
        return "\n".join(f"- {inline(v)}" for v in value)
    if isinstance(value, dict):
        return "\n".join(f"- **{k}:** {inline(v)}" for k, v in value.items())
    return re.sub(r"\n+", "\n\n", str(value).strip())


def slug(text):
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")


outline = yaml.safe_load((HERE / "outline.yaml").read_text())
fields = yaml.safe_load((HERE / "fields.yaml").read_text())["fields"]
defined = {f["name"] for group in fields.values() for f in group}

toc, body, thread = [], [], None
for number, item in enumerate(outline["items"], 1):
    item["id"] = SLUGS[number - 1]
    data = json.loads((RESULTS / f"{item['id']}.json").read_text())
    heading = f"{number}. {item['name']}"
    if item["category"] != thread:
        thread = item["category"]
        toc.append(f"\n**{thread}**\n")
    verdict = inline(find(data, "verdict_on_question", "test_of_the_question"))
    toc.append(f"{number}. [{item['name']}](#{slug(heading)}) - {verdict}")

    body.append(f"## {heading}\n")
    omitted = []
    for category, group in fields.items():
        parts = []
        for field in group:
            name = field["name"]
            if name == "name":
                continue
            value = find(data, name, category)
            if value in (None, "", [], {}):
                continue
            if is_uncertain(name, value, data):
                omitted.append(label(name))
                continue
            parts.append(f"**{label(name).capitalize()}**\n\n{block(value)}\n")
        if parts:
            body.append(f"### {CATEGORY_TITLES[category]}\n")
            body.extend(parts)
    extra = {k: v for k, v in data.items() if k not in defined | INTERNAL | set(fields)}
    if extra:
        body.append(f"### Other info\n\n{block(extra)}\n")
    if omitted:
        body.append(
            f"> Left out as uncertain: {', '.join(omitted)}. "
            f"See [results/{item['id']}.json](results/{item['id']}.json).\n"
        )

report = [
    f"# {outline['topic']}\n",
    f"**Angle:** {outline['angle'].strip()}\n",
    "Working notes, not finished copy. Many modern scholars were read only through reviews, "
    "abstracts or other writers: check each item's access status and open the source before citing it.\n",
    "## Contents",
    *toc,
    "",
    *body,
]
(HERE / "report.md").write_text("\n".join(report).rstrip() + "\n")
print(f"{len(outline['items'])} items written to {HERE / 'report.md'}")
