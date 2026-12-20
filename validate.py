"""Offline structural checks. No model calls or network."""
import json
from pathlib import Path
import re

root = Path(__file__).resolve().parent
rows = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
index = (root / "README.md").read_text(encoding="utf-8")
paths, titles, bodies = set(), set(), set()
for row in rows:
    slug = row["id"]
    path = row["path"]
    title = row["title"]
    if not re.fullmatch("[a-z0-9-]+", slug) or path != f"prompts/{slug}.md":
        raise ValueError(path)
    if path in paths or title in titles or f"[{title}]({path})" not in index:
        raise ValueError(title)
    file = root / path
    if file.is_symlink() or not file.resolve().is_relative_to(root):
        raise ValueError(path)
    text = file.read_text(encoding="utf-8")
    blocks = re.findall(r"\x60{3}text\n(.*?)\n\x60{3}", text, re.S)
    if len(blocks) != 1 or not text.startswith("# " + title + "\n"):
        raise ValueError(path)
    block = blocks[0]
    if ("[" + row["inputs"] + "]" not in block or "Deliver the following" not in block
            or len(block.split()) < 75 or block in bodies):
        raise ValueError(path)
    paths.add(path)
    titles.add(title)
    bodies.add(block)
if paths != {p.relative_to(root).as_posix() for p in (root / "prompts").glob("*.md")} or not paths:
    raise ValueError("Catalog mismatch")
for p in [root / "catalog.json", root / "README.md", *(root / name for name in paths)]:
    text = p.read_text(encoding="utf-8")
    if re.search(r"(?i)[a-z]:[\\/]users[\\/]|/home/|file:///|gh[pousr]_[a-z0-9]{30,}|sk-[a-z0-9]{32,}",text):
        raise ValueError(f"Review sensitive data in {p.name}")
    for url in re.findall(r"\]\(([^)]+)\)",text):
        if not url.startswith("https://") and not (p.parent / url).is_file():
            raise ValueError(url)
print(f"{len(paths)} standalone prompt files and index entries validated")
