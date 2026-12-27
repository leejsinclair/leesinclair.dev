"""Build report.md from synthesis.md, fields.yaml and results/*.json."""
import json, re
from pathlib import Path
import yaml

ROOT = Path(__file__).parent
SKIP = {"uncertain", "_source_file"}


def fmt(v, depth=0):
    pad = "  " * depth
    if isinstance(v, dict):
        rows = []
        for k, x in v.items():
            if "[uncertain]" in json.dumps(x):
                continue
            label = k.replace("_", " ").capitalize()
            rows.append(f"{pad}- **{label}:**\n{fmt(x, depth + 1)}" if isinstance(x, (dict, list))
                        else f"{pad}- **{label}:** {x}")
        return "\n".join(rows)
    if isinstance(v, list):
        return "\n".join(
            f"{pad}- " + (" | ".join(f"{k}: {y}" for k, y in x.items()) if isinstance(x, dict) else str(x))
            for x in v if "[uncertain]" not in json.dumps(x))
    return str(v)


def lookup(d, field):
    if field in d:
        return d[field]
    for v in d.values():
        if isinstance(v, dict) and field in v:
            return v[field]
    return None


outline = yaml.safe_load((ROOT / "outline.yaml").read_text())
cats = yaml.safe_load((ROOT / "fields.yaml").read_text())["fields"]
known = {f["name"] for fs in cats.values() for f in fs}
toc, body = [], []
for i, p in enumerate(sorted((ROOT / "results").glob("*.json")), 1):
    d = json.loads(p.read_text())
    title = p.stem.replace("_", " ")
    anchor = re.sub(r"[^\w\- ]", "", f"{i} {title}".lower()).replace(" ", "-")
    toc.append(f"{i}. [{title}](#{anchor})")
    body.append(f"## {i}. {title}")
    omitted = []

    def add(name):
        v = lookup(d, name)
        if v in (None, "", [], {}):
            return
        if name in d.get("uncertain", []) or (isinstance(v, str) and "[uncertain]" in v):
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

out = [f"# {outline['topic']}", (ROOT / "synthesis.md").read_text().strip(),
       "## Sources in detail", "\n".join(toc), *body]
(ROOT / "report.md").write_text("\n\n".join(out) + "\n")
print(f"{len(toc)} items written")
