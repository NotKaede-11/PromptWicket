"""Regression tests for navigation, extraction and intentionally damaged copies."""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from validate import ROOT, catalog, extract, validate


class LibraryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        for name in ("catalog.json", "AGENTS.md", "README.md", "LICENSE", "CASES.md"):
            shutil.copy(ROOT / name, self.root / name)
        shutil.copytree(ROOT / "prompts", self.root / "prompts")
        self.rows = catalog(self.root)
        self.first = self.root / self.rows[0]["path"]

    def write_catalog(self):
        (self.root / "catalog.json").write_text(json.dumps(self.rows), encoding="utf-8")

    def append(self, file, text):
        with file.open("a", encoding="utf-8") as out:
            out.write("\n" + text + "\n")

    def test_library(self):
        expected = len(self.rows), len({r["category"] for r in self.rows})
        self.assertEqual(validate(self.root), expected)

    def test_duplicate_catalog_id(self):
        self.rows.append(self.rows[0])
        self.write_catalog()
        with self.assertRaisesRegex(ValueError, "Duplicate id"):
            catalog(self.root)

    def test_disallow_catalog_traversal(self):
        self.rows[0]["path"] = "prompts/../README.md"
        self.write_catalog()
        with self.assertRaisesRegex(ValueError, "Bad path"):
            catalog(self.root)

    def test_extra_block(self):
        self.append(self.first, (chr(96) * 3 + "text\nsecond block\n" + chr(96) * 3))
        with self.assertRaisesRegex(ValueError, "one block"):
            validate(self.root)

    def test_local_uri(self):
        self.append(self.first, "file:///" + "synthetic")
        with self.assertRaisesRegex(ValueError, "sensitive"):
            validate(self.root)

    def test_broken_relative_link(self):
        self.append(self.first, "[broken](../../missing.md)")
        with self.assertRaisesRegex(ValueError, "Broken link"):
            validate(self.root)

    def test_missing_category_link(self):
        index = self.first.parent / "README.md"
        index.write_text(index.read_text(encoding="utf-8").replace(self.first.name, "missing.md"),
                         encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "index entry"):
            validate(self.root)

    def test_leftover_flat_prompt(self):
        self.append(self.root / "prompts" / "stray.md", "unlisted")
        with self.assertRaisesRegex(ValueError, "Unlisted"):
            validate(self.root)

    def test_source_points_to_wrong_page(self):
        source = self.rows[0]["source"]
        text = self.first.read_text(encoding="utf-8")
        self.first.write_text(text.replace(source["url"], self.rows[1]["source"]["url"]),
                              encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Source mismatch"):
            validate(self.root)

    def test_source_not_part_of_prompt(self):
        row = self.rows[0]
        block = extract(self.root, row)
        page = self.first.read_text(encoding="utf-8")
        self.first.write_text(page.replace(block, block + "\n" + row["source"]["url"]),
                              encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Source inside prompt"):
            validate(self.root)

    def test_invalid_source_url(self):
        for value in ("http://example.org", "https:///missing", "https://user@example.org/",
                      "https://example.org/has spaces", "https://example.org:99999/"):
            with self.subTest(value=value):
                self.rows[0]["source"]["url"] = value
                self.write_catalog()
                with self.assertRaisesRegex(ValueError, "Invalid source"):
                    catalog(self.root)

    def test_missing_source(self):
        del self.rows[0]["source"]
        self.write_catalog()
        with self.assertRaisesRegex(ValueError, "Invalid source"):
            catalog(self.root)

    def test_copied_procedure(self):
        a, b = [r for r in self.rows if r["mode"] == "task"][:2]
        page = self.root / b["path"]
        original = extract(self.root, b)
        copied = extract(self.root, a).replace(a["inputs"], b["inputs"])
        copied = copied.replace(a["deliverable"], b["deliverable"])
        copied = copied.replace(a["check"], b["check"])
        copied = re.sub(r"^([1-9]\d*)\. .+$", r"\1. Changed heading", copied, flags=re.M)
        text = page.read_text(encoding="utf-8").replace(original, copied)
        page.write_text(text, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Duplicate workflow"):
            validate(self.root)

    def test_missing_decisive_check(self):
        row = next(r for r in self.rows if r["id"] == "debug")
        page = self.root / row["path"]
        text = page.read_text(encoding="utf-8")
        page.write_text(text.replace(row["check"], "Looks good."), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Missing task check"):
            validate(self.root)

    def test_moved_pause(self):
        row = next(r for r in self.rows if r["mode"] == "interactive")
        page = self.root / row["path"]
        original = extract(self.root, row)
        head, rest = original.split("\n\n", 1)
        replacement = re.sub("wait|pause", "proceed", head, flags=re.I)
        text = page.read_text(encoding="utf-8").replace(original, replacement + "\n\n" + rest)
        page.write_text(text, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Missing pause"):
            validate(self.root)

    def test_broken_numbered_route(self):
        page = self.first
        text = page.read_text(encoding="utf-8").replace("\n2. ", "\n4. ", 1)
        page.write_text(text, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "workflow order"):
            validate(self.root)

    def test_interactive_turn(self):
        row = next(r for r in self.rows if r["mode"] == "interactive")
        page = self.root / row["path"]
        page.write_text(re.sub("wait", "continue", page.read_text(encoding="utf-8"),
                               flags=re.I), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Missing pause"):
            validate(self.root)


class SelectionTests(unittest.TestCase):
    def select(self, *args):
        return subprocess.run([sys.executable, "-B", str(ROOT / "choose.py"), *args],
                              capture_output=True, text=True, encoding="utf-8")

    def test_all_ids(self):
        output = self.select()
        self.assertEqual(output.returncode, 0, output.stderr)
        self.assertEqual([line.split()[0] for line in output.stdout.splitlines()],
                         [r["id"] for r in catalog()])

    def test_print_only_body(self):
        for row in catalog():
            result = self.select(row["id"])
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout, extract(ROOT, row) + "\n")
            self.assertNotIn("**Example brief**", result.stdout)
            self.assertNotIn(row["source"]["url"], result.stdout)

    def test_unknown_id(self):
        result = self.select("../README.md")
        self.assertEqual(result.returncode, 2)
        self.assertFalse(result.stdout)
