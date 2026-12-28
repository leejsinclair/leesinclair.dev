"""Build report.md from synthesis.md, outline.yaml, fields.yaml and results/*.json."""
import json, re
from pathlib import Path
import yaml

ROOT = Path(__file__).parent
SKIP = {"uncertain", "_source_file"}
# Short form of each item's claim_tested field, for the table of contents.
CLAIM = [
    "Conceptual argument", "Conceptual argument", "Conceptual argument", "Conceptual argument",
    "Conceptual argument", "Conceptual argument", "Conceptual argument",
    "Beliefs about origin (no AI)", "Conceptual argument", "Conceptual argument",
    "Conceptual argument and a dispute of fact", "AI-label penalty and boost to human work",
    "Boost to human work", "AI-label penalty", "Effect of believed author, and blind preference",
    "Blind preference", "AI-label penalty", "Mechanism (effort)",
    "AI-label penalty, ratings and behaviour", "Real behaviour", "Real behaviour (news, an analogue)",
    "Real behaviour (markets)", "Real behaviour and stated attitudes", "Label uptake and real behaviour",
]



def fmt(v, depth=0):
    pad = "  " * depth
    if isinstance(v, dict):
        rows = []
        for k, x in v.items():
            if "[uncertain" in json.dumps(x):
                continue
            label = k.replace("_", " ").capitalize()
            rows.append(f"{pad}- **{label}:**\n{fmt(x, depth + 1)}" if isinstance(x, (dict, list))
                        else f"{pad}- **{label}:** {x}")
        return "\n".join(rows)
    if isinstance(v, list):
        return "\n".join(
            f"{pad}- " + (" | ".join(f"{k}: {y}" for k, y in x.items()) if isinstance(x, dict) else str(x))
            for x in v if "[uncertain" not in json.dumps(x))
    return str(v)


def lookup(d, field):
    if field in d:
        return d[field]
    for v in d.values():
        if isinstance(v, dict) and field in v:
            return v[field]
    return None


def slug(name):
    return re.sub(r"[^\w ]", "", name).replace(" ", "_")


outline = yaml.safe_load((ROOT / "outline.yaml").read_text())
cats = yaml.safe_load((ROOT / "fields.yaml").read_text())["fields"]
known = {f["name"] for fs in cats.values() for f in fs}
files = {p.stem: p for p in (ROOT / "results").glob("*.json")}
assert len(CLAIM) == len(outline["items"])
toc, body = [], []
for i, item in enumerate(outline["items"], 1):
    title = item["name"]
    d = json.loads(files.pop(slug(title)).read_text())
    heading = f"{i}. {title}"
    anchor = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
    toc.append(f"{i}. [{title}](#{anchor}) - {CLAIM[i - 1]}")
    body.append(f"## {heading}")
    omitted = []

    def add(name):
        v = lookup(d, name)
        if v in (None, "", [], {}):
            return
        if name in d.get("uncertain", []) or (isinstance(v, str) and "[uncertain" in v):
            omitted.append(name)
            return
        body.append(f"**{name.replace('_', ' ').capitalize()}**\n\n{fmt(v)}")

    for cat, fs in cats.items():
        body.append(f"### {cat.replace('_', ' ').capitalize()}")
        for f in fs:
            add(f["name"])
    extra = [k for k in d if k not in known | SKIP | set(cats)]
    if extra:
        body.append("### Other info")
        for k in extra:
            add(k)
    if omitted:
        body.append("Left out as uncertain:\n\n" + "\n".join(f"- {o}" for o in omitted))

if files:
    raise SystemExit(f"Results with no outline item: {sorted(files)}")

out = [f"# {outline['topic']}", (ROOT / "synthesis.md").read_text().strip(),
       "## Sources in detail", "\n".join(toc), *body]
(ROOT / "report.md").write_text("\n\n".join(out) + "\n")
print(f"{len(toc)} items written")
