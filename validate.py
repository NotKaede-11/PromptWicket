"""Check navigation and copyable content locally, without contacting a model."""
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
SENSITIVE = re.compile(
    r"(?i)(?:[a-z]:[\\/]+users[\\/]|/(?:home|users)/|file://|"
    r"gh[pousr]_[a-z0-9]{30,}|sk-[a-z0-9_-]{32,}|"
    r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|"
    r"https?://(?:localhost|127\.0\.0\.1|\[::1\])(?=[:/]|$))"
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(root, path):
    file = root / path
    require(file.resolve() == file and file.is_file(), f"Missing or redirected file {path}")
    text = file.read_text(encoding="utf-8")
    require(not SENSITIVE.search(text), f"Review sensitive content in {path}")
    return text


def valid_source(source):
    """Check the public link's shape without fetching or executing remote content."""
    if not isinstance(source, dict):
        return False
    label, url = source.get("label"), source.get("url")
    if not isinstance(label, str) or not label.strip() or re.search(r"[\[\]\r\n]", label):
        return False
    if not isinstance(url, str) or re.search(r"[\s\\()]", url):
        return False
    try:
        parts = urlsplit(url)
        return (parts.scheme == "https" and parts.username is None and bool(parts.hostname)
                and "." in parts.hostname and parts.port in (None, 443))
    except ValueError:
        return False


def catalog(root=ROOT):
    rows = json.loads(read(root, "catalog.json"))
    require(isinstance(rows, list) and rows, "Empty catalog")
    fields = {"id", "title", "category", "path", "inputs", "mode", "deliverable", "check"}
    for row in rows:
        require(isinstance(row, dict) and all(isinstance(row.get(k), str)
                and row[k].strip() for k in fields), "Incomplete catalog entry")
        slug = row["id"]
        require(valid_source(row.get("source")), f"Invalid source for {slug}")
        require(re.fullmatch(SLUG, slug), "Invalid ID")
        name = "resume-work" if slug == "resume" else slug
        require(re.fullmatch(fr"prompts/{SLUG}/{name}\.md", row["path"]), f"Bad path for {slug}")
        require(row["mode"] in ("task", "interactive", "multi-stage"), f"Unknown mode for {slug}")
    for key in ("id", "title", "path"):
        require(len({r[key] for r in rows}) == len(rows), f"Duplicate {key}")
    return rows


def extract(root, row):
    text = read(root, row["path"])
    fence = chr(96) * 3
    blocks = re.findall(fr"^{fence}text\n(.+?)\n{fence}$", text, re.M | re.S)
    require(len(blocks) == 1 and text.count(fence) == 2, f"Expected one block in {row['path']}")
    return blocks[0].strip()


def check_prompt(row, text, body):
    path = row["path"]
    before, after = text.split(body, 1)
    require(f"\n# {row['title']}\n" in before and "**Bring** " in before
            and "**Example brief**\n\n> " in before and "## Copy this prompt" in before
            and "## What a useful answer looks like\n\n" in after, f"Incomplete page {path}")
    source = row["source"]
    require(source["url"] not in body, f"Source inside prompt in {path}")
    link = f"[{source['label']}]({source['url']})"
    note = after.partition("## Why this check matters\n\n")[2]
    require(link in note and note.replace(link, "").strip(), f"Source mismatch in {path}")
    stages = re.findall(r"^([1-9]\d*)\. [^\n]+\n\n", body, re.M)
    require(list(map(int, stages)) == list(range(1, len(stages) + 1)),
            f"Check workflow order in {path}")
    if row["mode"] == "interactive":
        require(re.search(r"\b(wait|pause)\b", body.split("\n\n", 1)[0], re.I), f"Missing pause in {path}")
    require(row["check"] in body, f"Missing task check in {path}")
    if row["mode"] == "multi-stage":
        require(bool(stages) and all(x in body.lower() for x in ("[source]", "checkpoint", "baseline", "pass two")),
                f"Check portfolio evidence in {path}")
    else:
        require(f"[{row['inputs']}]" in body and row["deliverable"] in body,
                f"Input or deliverable mismatch in {path}")


def check_links(root, path, text):
    for link in re.findall(r"\]\(([^)]+)\)", text):
        if link.startswith("https://"):
            continue
        target = (root / path).parent / link.split("#", 1)[0]
        require(target.resolve().is_relative_to(root) and target.is_file(),
                f"Broken link in {path} to {link}")


def validate(root=ROOT):
    root = root.resolve()
    rows = catalog(root)
    pages = {p: read(root, p) for p in ("README.md", "AGENTS.md", "CASES.md")}
    index = pages["README.md"]
    groups, bodies, procedures = {}, set(), {}
    for row in rows:
        path = row["path"]
        folder, filename = path.rsplit("/", 1)
        contents = folder + "/README.md"
        title, category = row["title"], row["category"]
        if contents not in pages:
            pages[contents] = read(root, contents)
        require(groups.setdefault(category, folder) == folder
                and f"[{category}]({contents})" in index
                and f"# {category}\n" in pages[contents], f"Category mismatch in {path}")
        require(f"[{title}]({path})" in index and f"[{title}]({filename})" in pages[contents],
                f"Missing index entry for {path}")
        pages[path] = read(root, path)
        body = extract(root, row)
        check_prompt(row, pages[path], body)
        # Look for substantial copied instructions even when the headings or order change.
        paragraphs = {" ".join(p.casefold().split()) for p in body.split("\n\n")
                      if len(p.split()) >= 25}
        require(len(paragraphs) >= 3, f"Insufficient instructions in {path}")
        for previous, other in procedures.items():
            shared = paragraphs & other
            require(len(shared) < 3 or len(shared) * 2 < min(len(paragraphs), len(other)),
                    f"Duplicate workflow in {path} and {previous}")
        require(body not in bodies, f"Duplicate workflow in {path}")
        bodies.add(body)
        procedures[path] = paragraphs
    actual = {p.relative_to(root).as_posix() for p in (root / "prompts").rglob("*.md")}
    require(actual == {p for p in pages if p.startswith("prompts/")}, "Unlisted Markdown")
    for path, text in pages.items():
        check_links(root, path, text)
    return len(rows), len(groups)


if __name__ == "__main__":
    count, groups = validate()
    print(f"Checked {count} prompts across {groups} categories. No model calls.")
