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
    "debate": "Debate",
    "essay_use": "Essay use",
    "sources": "Sources",
}
THREADS = {
    "crisis": "The crisis",
    "assembly": "Assembly culture",
    "one-person": "One person",
    "geography": "Geography",
    "interpretation": "How we know, and what counts",
}
# Short table-of-contents labels, condensed by hand from each file's date and confidence_level.
TOC = {
    "attica-before-solon": ("7th century BC", "Cylon's coup probable to secure in outline"),
    "debt-crisis-stasis": ("late 7th century to 594/3 BC", "enslavement secure; debt as main cause probable"),
    "homeric-assemblies": ("poems 8th or 7th century BC", "scenes secure; how far they reflect a real society disputed"),
    "greek-assemblies-elsewhere": ("about 700 to 550 BC", "inscriptions secure; details of Sparta's Rhetra disputed"),
    "early-popular-governments": ("mostly 6th century BC", "Cyrene probable; Megara disputed"),
    "assemblies-beyond-greece": ("from the early 2nd millennium BC", "assemblies secure; influence on Athens unproven"),
    "how-solon-was-chosen": ("594/3 BC", "archonship secure; how the choice was made uncertain"),
    "why-one-person": ("mostly 6th century BC, some dates uncertain", "Pittacus' rule secure; Demonax probable"),
    "solons-reforms": ("594/3 BC, date of the laws disputed", "debt relief secure; Council of 400 disputed"),
    "after-solon": ("about 590 to 579 BC", "breakdown probable; board of ten contested"),
    "plain-coast-hill-peisistratus": ("6th century BC", "tyranny secure; regional factions probable"),
    "how-united-was-attica": ("up to 508/7 BC", "new institutions secure; date of union disputed"),
    "cleisthenes-trittyes": ("508/7 BC", "thirty trittyes secure in outline; purpose disputed"),
    "first-test-of-system": ("508/7 to about 480 BC, some dates uncertain", "victories secure; authorship of ostracism disputed"),
    "when-did-democracy-begin": ("594/3, 508/7 or 462/1 BC", "reforms secure in outline; starting point disputed"),
    "evidence-problem": ("sources from the 6th century BC to about AD 100", "core of the poems probable; exact wording disputed"),
}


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
    data = json.loads((RESULTS / f"{item['id']}.json").read_text())
    heading = f"{number}. {item['name']}"
    if item["category"] != thread:
        thread = item["category"]
        toc.append(f"\n**{THREADS[thread]}**\n")
    date, confidence = TOC[item["id"]]
    toc.append(f"{number}. [{item['name']}](#{slug(heading)}) - Date: {date} | Confidence: {confidence}")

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
    f"**Central question:** {outline['central_question'].strip()}\n",
    f"**Open question:** {outline['open_question'].strip()}\n",
    "Working notes, not finished copy. Many modern scholars were read only through reviews, "
    "abstracts or other writers: check each item's access status and open the source before citing it.\n",
    "## Contents",
    *toc,
    "",
    *body,
]
(HERE / "report.md").write_text("\n".join(report).rstrip() + "\n")
print(f"{len(outline['items'])} items written to {HERE / 'report.md'}")
