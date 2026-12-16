"""Synthetic, stdlib-only tests. Run with python3 -B -m unittest discover -s <this directory>."""

import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
from urllib.parse import quote


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "knowledge.py"
SPEC = importlib.util.spec_from_file_location("knowledge", SCRIPT)
knowledge = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(knowledge)


class KnowledgeTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name) / "archive"
        self.root.mkdir()

    def write(self, name, content):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return path

    def page(self, name="guide.html", text="Archive prose", title="A guide", extra=""):
        return self.write(name, '<!doctype html><html><head><title>' + title
                          + '</title></head><body><h1 id="start">A heading</h1><p>' + text
                          + '</p>' + extra + '</body></html>')

    def meta(self, name="guide.html", **values):
        return self.write(name + ".meta.json", json.dumps(values))

    def command(self, name, *extra, expected=0):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            status = knowledge.main([name, *extra, "--root", str(self.root)])
        result = json.loads(output.getvalue())
        self.assertEqual(status, expected, result)
        return result

    def catalog(self):
        return json.loads((self.root / "knowledge-catalog.json").read_text(encoding="utf-8"))

    def snapshot(self):
        return {path.relative_to(self.root).as_posix(): (path.read_bytes(), path.stat().st_mtime_ns, path.stat().st_mode)
                for path in self.root.rglob("*") if path.is_file() and not path.is_symlink()}

    def codes(self, result, key="errors"):
        return {item["code"] for item in result[key]}

    def test_add_edit_delete_and_determinism(self):
        original = self.page()
        raw = original.read_bytes()
        self.command("rebuild")
        self.assertEqual(original.read_bytes(), raw)
        initial = self.snapshot()
        self.command("rebuild")
        self.assertEqual({name: value[0] for name, value in initial.items()},
                         {name: value[0] for name, value in self.snapshot().items()})
        self.command("check")
        self.page("second.htm", "New prose")
        self.command("check", expected=1)
        self.command("rebuild")
        self.assertEqual(len(self.catalog()["documents"]), 2)
        self.page(text="Edited prose")
        self.assertIn("stale-output", self.codes(self.command("check", expected=1)))
        self.command("rebuild")
        self.assertTrue(self.command("search", "Edited")["results"])
        (self.root / "second.htm").unlink()
        self.command("check", expected=1)
        self.command("rebuild")
        self.assertEqual([doc["path"] for doc in self.catalog()["documents"]], ["guide.html"])
        self.assertNotIn("second.htm", (self.root / "index.html").read_text())

    def test_source_hash_detects_even_nonsearchable_edits(self):
        path = self.page(extra="<script>const original=1;</script>")
        self.command("rebuild")
        path.write_text(path.read_text().replace("original=1", "original=2"))
        result = self.command("check", expected=1)
        self.assertIn("stale-output", self.codes(result))

    def test_metadata_hash_and_output_tampering(self):
        self.page()
        self.meta(status="reference", last_verified="2026-12-01", code_revision="abc123")
        self.command("rebuild")
        self.meta(status="historical", last_verified="unknown")
        self.command("check", expected=1)
        self.command("rebuild")
        for name in knowledge.OUTPUTS:
            with self.subTest(output=name):
                original = (self.root / name).read_text()
                (self.root / name).write_text(original + " ")
                result = self.command("check", expected=1)
                self.assertTrue(any(item["path"] == name for item in result["errors"]))
                (self.root / name).write_text(original)
        self.command("check")

    def test_status_and_provenance_are_never_inferred(self):
        path = self.page()
        os.utime(path, (1, 1))
        self.command("rebuild")
        doc = self.catalog()["documents"][0]
        self.assertEqual(doc["status"], "unknown")
        self.assertIsNone(doc["last_verified"])
        self.assertIsNone(doc["code_revision"])
        self.assertIsNone(doc["generator"])
        self.assertEqual(doc["sources"], [])
        self.assertEqual(doc["id"], "path:guide.html")

    def test_sidecar_stable_id_survives_rename(self):
        page = self.page()
        metadata = self.meta(id="guide-stable", title="Curated title", topic="Examples", status="discussion",
                             sources=["https://example.invalid/spec"], last_verified="2026-12-01T10:12:13Z")
        self.command("rebuild")
        page.rename(self.root / "renamed.html")
        metadata.rename(self.root / "renamed.html.meta.json")
        self.command("rebuild")
        doc = self.catalog()["documents"][0]
        self.assertEqual((doc["id"], doc["title"], doc["topic"]), ("guide-stable", "Curated title", "Examples"))
        self.assertEqual(doc["status"], "discussion")

    def test_nested_collection_index_is_public(self):
        self.page("collection/index.html", "A standalone collection")
        self.page("collection/nested.html", "Nested article")
        self.command("rebuild")
        self.assertEqual([doc["path"] for doc in self.catalog()["documents"]],
                         ["collection/index.html", "collection/nested.html"])
        self.assertEqual(self.command("check")["documents"], 2)
        self.assertEqual(self.command("search", "standalone")["results"][0]["path"], "collection/index.html")

    def test_excludes_sources_backups_hidden_private_and_test_outputs(self):
        directories = ["topic-src", "nested/model-src", "src", "source", "sources", "private", "private-notes", "_private",
                       ".hidden", ".git", "backups", "backup", "backup-2026-12-01", "backups_2026-12-01", "_backups",
                       "vendor", "node_modules", "check", "checks", "_checks", "test", "test-results", "test-output", "tests", "playwright-report"]
        for name in directories:
            self.page(name + "/hidden.html", "Do not index")
        for name in (".hidden.html", "guide.bak.html", "guide.backup.html", "guide-backup.htm"):
            self.page(name, "Do not index")
        self.page("public.HTML")
        self.command("rebuild")
        self.assertEqual([doc["path"] for doc in self.catalog()["documents"]], ["public.HTML"])
        self.assertFalse(self.command("search", "Do not index")["results"])

    def test_all_prose_svg_tooltips_and_no_script_style_head_text(self):
        long_body = "padding " * 20000 + "Searchable tailword"
        self.page(text='A pay<strong>ment</strong> works ' + long_body, title="Head-only title",
                  extra='<style>.styleonly{color:blue}</style><script>const s="scriptonly";</script>'
                        '<svg><title>SVG tooltip phrase</title><text>Visible diagram label</text></svg>'
                        '<span title="Native tooltip phrase">Visible term</span><img alt="Alternative phrase" src="data:image/png;base64,AA==">')
        self.command("rebuild")
        search = json.loads((self.root / "knowledge-search.json").read_text())
        text = " ".join(section["text"] for section in search["sections"])
        for phrase in ("payment", "tailword", "SVG tooltip phrase", "Visible diagram label", "Native tooltip phrase", "Alternative phrase"):
            self.assertIn(phrase, text)
            self.assertTrue(self.command("search", phrase)["results"])
        for phrase in ("Head-only title", "styleonly", "scriptonly"):
            self.assertNotIn(phrase, text)
        for phrase in ("styleonly", "scriptonly"):
            self.assertFalse(self.command("search", phrase)["results"])
        self.assertGreater(len(text), 100000)

    def test_cjk_substring_and_percent_encoded_unicode_paths(self):
        name = "collection/\u77e5\u8bc6 page.html"
        anchor = "\u652f\u4ed8 step"
        phrase = "\u652f\u4ed8\u6d41\u7a0b\u4e0e\u7ed3\u7b97"
        self.page(name, phrase, extra='<h2 id="' + anchor + '">Section</h2><p>' + phrase + '</p>')
        self.page(extra='<a href="' + quote(name) + "#" + quote(anchor) + '">Encoded</a>'
                        '<a href="' + name + "#" + anchor + '">Unicode</a>')
        self.command("rebuild")
        result = self.command("search", "\u4ed8\u6d41\u7a0b")
        self.assertTrue(any(row["anchor"] == anchor and row["url"].endswith("#" + quote(anchor)) for row in result["results"]))
        self.command("check")

    def test_real_section_anchors_not_fabricated_slugs(self):
        self.page(extra='<section id="container:anchor"><h2>No heading ID</h2><p>Container phrase</p></section>'
                        '<h2>Unanchored heading</h2><p>Unanchored phrase</p>'
                        '<h2><a name="legacy" id="different"></a>Legacy heading</h2><p>Legacy phrase</p>')
        self.command("rebuild")
        self.assertEqual(self.command("search", "Container phrase")["results"][0]["anchor"], "container:anchor")
        self.assertIsNone(self.command("search", "Unanchored phrase")["results"][0]["anchor"])
        self.assertEqual(self.command("search", "Legacy phrase")["results"][0]["anchor"], "different")
        path = self.root / "guide.html"
        path.write_text(path.read_text().replace("</body>", '<a href="#legacy">Named anchor</a></body>'))
        self.command("rebuild")
        self.command("check")

    def test_anchored_blocks_without_headings_keep_their_real_anchors(self):
        self.page(extra='<section id="block-anchor"><p>Standalone section prose</p></section>'
                        '<p id="paragraph-anchor">Standalone paragraph prose</p>')
        self.command("rebuild")
        section = self.command("search", "Standalone section")["results"][0]
        paragraph = self.command("search", "Standalone paragraph")["results"][0]
        self.assertEqual(section["url"], "guide.html#block-anchor")
        self.assertEqual(paragraph["url"], "guide.html#paragraph-anchor")
        self.command("check")

    def test_local_file_urls_encoded_assets_and_directory_indexes(self):
        target = self.page("collection/index.html", extra='<h2 id="part two">Part two</h2>')
        self.write("assets/icon blue.svg", '<svg xmlns="http://www.w3.org/2000/svg"/>')
        self.write("assets/small.png", "fake image")
        self.write("assets/large.png", "fake image")
        self.write("assets/theme.css", "body{}")
        self.page(extra='<a href="' + target.as_uri() + '#part%20two">File URL</a>'
                        '<a href="collection/">Collection</a><img src="assets/icon%20blue.svg">'
                        '<img srcset="assets/small.png 1x, assets/large.png 2x">'
                        '<link rel="stylesheet" href="assets/theme.css">'
                        '<a href="https://example.invalid/never-fetched">External</a>')
        self.command("rebuild")
        self.command("check")

    def test_srcset_data_urls_do_not_hide_later_local_assets(self):
        self.page(extra='<img srcset="data:image/png;base64,AAAA 1x, missing.png 2x">')
        self.assertIn("missing-target", self.codes(self.command("rebuild", expected=1)))
        self.write("missing.png", "synthetic image")
        self.command("rebuild")
        self.assertEqual(list(knowledge.srcset_urls("one.png,two.png 2x")), ["one.png", "two.png"])
        self.assertEqual(list(knowledge.srcset_urls("data:image/png;base64,AAAA, two.png 2x")),
                         ["data:image/png;base64,AAAA", "two.png"])

    def test_missing_local_assets_and_missing_anchor_are_errors(self):
        self.page(extra='<a href="#missing">Broken</a><img src="absent.svg">')
        result = self.command("rebuild", expected=1)
        self.assertTrue({"missing-target", "missing-anchor"}.issubset(self.codes(result)))
        self.assertFalse((self.root / "index.html").exists())

    def test_external_file_citations_warn_without_crawling(self):
        self.page(extra='<a href="file:///outside/not-a-real-source.py#L42">Source</a>')
        result = self.command("rebuild")
        self.assertIn("external-file", self.codes(result, "warnings"))
        self.command("check")

    def test_external_file_assets_are_errors(self):
        for url in ("file:///outside/image.png", "file://other-host/image.png"):
            with self.subTest(url=url):
                self.page(extra='<img src="' + url + '">')
                self.command("rebuild", expected=1)

    def test_relative_and_encoded_root_escapes_are_errors(self):
        for link in ("../outside.html", "%2e%2e/outside.html", "/outside/page.html", "..%2foutside.html", "bad%00path.html"):
            with self.subTest(link=link):
                self.page(extra='<a href="' + link + '">Escape</a>')
                result = self.command("rebuild", expected=1)
                self.assertTrue({"root-escape", "unsafe-path"} & self.codes(result))

    def test_executable_href_is_an_error(self):
        for link in ("javascript:alert(1)", "JaVaScRiPt:alert(1)", "java&#10;script:alert(1)",
                     "jav%61script:alert(1)", "vbscript:evil", "data:text/html,evil"):
            with self.subTest(link=link):
                self.page(extra='<a href="' + link + '">Unsafe</a>')
                self.assertIn("unsafe-url", self.codes(self.command("rebuild", expected=1)))

    def test_symlink_documents_directories_and_sidecars_are_not_followed(self):
        external = Path(self.temporary.name) / "outside"
        external.mkdir()
        (external / "outside.html").write_text("Outside private prose")
        (self.root / "directory-link").symlink_to(external, target_is_directory=True)
        (self.root / "file-link.html").symlink_to(external / "outside.html")
        self.page()
        result = self.command("rebuild")
        self.assertEqual(result["documents"], 1)
        self.assertIn("symlink-skipped", self.codes(result, "warnings"))
        self.assertFalse(self.command("search", "Outside private prose")["results"])
        (self.root / "guide.html.meta.json").symlink_to(external / "outside.html")
        self.assertIn("symlink", self.codes(self.command("rebuild", expected=1)))

    def test_links_via_even_in_root_symlinks_are_errors(self):
        self.page("target.html")
        (self.root / "alias.html").symlink_to(self.root / "target.html")
        self.page(extra='<a href="alias.html#start">Alias</a>')
        self.assertIn("symlink-link", self.codes(self.command("rebuild", expected=1)))
        (self.root / "alias.html").unlink()
        self.write("collection/index.html", "<p>Collection</p>")
        (self.root / "alias").symlink_to(self.root / "collection", target_is_directory=True)
        self.page(extra='<a href="alias/">Alias directory</a>')
        self.assertIn("symlink-link", self.codes(self.command("rebuild", expected=1)))

    def test_symlink_root_is_rejected(self):
        alias = Path(self.temporary.name) / "alias"
        alias.symlink_to(self.root, target_is_directory=True)
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            status = knowledge.main(["rebuild", "--root", str(alias)])
        self.assertEqual(status, 1)
        self.assertIn("symlink", output.getvalue())
        self.assertFalse(list(self.root.iterdir()))

    def test_output_symlink_never_clobbers_target(self):
        self.page()
        external = Path(self.temporary.name) / "outside.json"
        external.write_text("Do not overwrite")
        (self.root / "knowledge-catalog.json").symlink_to(external)
        result = self.command("rebuild", expected=1)
        self.assertIn("output-symlink", self.codes(result))
        self.assertEqual(external.read_text(), "Do not overwrite")
        self.command("check", expected=1)
        self.assertEqual(external.read_text(), "Do not overwrite")
        self.command("search", "Archive")
        self.assertEqual(external.read_text(), "Do not overwrite")

    def test_duplicate_metadata_ids_and_duplicate_json_keys(self):
        self.page()
        self.page("second.html")
        self.meta(id="same")
        self.meta("second.html", id="same")
        self.assertIn("duplicate-id", self.codes(self.command("rebuild", expected=1)))
        self.write("second.html.meta.json", '{"id":"first","id":"second"}')
        self.assertIn("metadata", self.codes(self.command("rebuild", expected=1)))

    def test_metadata_schema_rejects_invalid_types_syntax_and_dates(self):
        self.page()
        invalid = ['{', '[]', '{"title":null}', '{"id":2}', '{"sources":"not-a-list"}',
                   '{"sources":[null]}', '{"sources":[""]}', '{"status":"current-ish"}',
                   '{"status":"unknown"}', '{"last_verified":"2026-02-30"}',
                   '{"last_verified":"yesterday"}', '{"code_revision":false}', '{"unrecognized":true}']
        for payload in invalid:
            with self.subTest(payload=payload):
                self.write("guide.html.meta.json", payload)
                self.assertIn("metadata", self.codes(self.command("rebuild", expected=1)))

    def test_duplicate_html_ids_and_malformed_legacy_tags_warn(self):
        self.page(extra='<h2 id="start">Duplicate anchor</h2></unexpected>')
        result = self.command("rebuild")
        self.assertTrue({"duplicate-anchor", "legacy-html"}.issubset(self.codes(result, "warnings")))
        self.command("check")

    def test_generator_existence_is_checked_only_inside_archive(self):
        self.page()
        self.meta(generator="topic-src/build.py")
        self.assertIn("missing-generator", self.codes(self.command("rebuild", expected=1)))
        self.write("topic-src/build.py", 'raise RuntimeError("Must never execute")')
        self.command("rebuild")
        self.meta(generator=str(Path(self.temporary.name) / "missing-external.py"))
        self.assertIn("external-generator", self.codes(self.command("rebuild"), "warnings"))
        self.meta(generator="https://example.invalid/build.py")
        self.assertIn("external-generator", self.codes(self.command("rebuild"), "warnings"))

    def test_portal_json_and_fallback_are_safe(self):
        dangerous = '</script><script>alert("escaped")</script><img src=x onerror=evil>& __DATA__ __FALLBACK__'
        self.page(text='&lt;/script&gt; &lt;img src=x onerror=evil&gt; "quoted" &amp; text')
        self.meta(title=dangerous, topic='Topic & "quoted" <unsafe>', sources=[dangerous], id=dangerous)
        self.command("rebuild")
        portal = (self.root / "index.html").read_text()
        self.assertTrue(portal.startswith(knowledge.MARKER + "\n"))
        self.assertNotIn(dangerous, portal)
        self.assertNotIn('<img src=x onerror=evil>', portal)
        self.assertIn('&lt;script&gt;', portal)
        self.assertIn('\\u003c/script\\u003e', portal)
        start = portal.index('<script id="knowledge-data" type="application/json">')
        embedded = portal[start:].split('>', 1)[1].split('</script>', 1)[0]
        payload = json.loads(embedded)
        self.assertEqual(payload["catalog"]["documents"][0]["title"], dangerous)
        self.assertEqual(portal.count('<script'), 2)
        self.assertNotIn('fetch(', portal)
        self.assertNotIn('innerHTML', portal)
        self.assertIn('element(\'mark\'', portal)
        self.assertIn("ArrowDown", portal)
        self.assertIn('color-scheme:light dark', portal)

    def test_read_only_search_and_check_with_fresh_stale_fallback(self):
        self.page()
        self.command("rebuild")
        before = self.snapshot()
        self.command("check")
        self.command("search", "Archive")
        self.assertEqual(before, self.snapshot())
        self.page(text="Newest live phrase")
        before = self.snapshot()
        check = self.command("check", expected=1)
        self.assertIn("stale-output", self.codes(check))
        search = self.command("search", "Newest live")
        self.assertTrue(search["results"])
        self.assertIn("stale-output", self.codes(search, "warnings"))
        self.assertEqual(before, self.snapshot())
        for name in knowledge.OUTPUTS:
            (self.root / name).unlink()
        before = self.snapshot()
        self.command("search", "Newest live")
        self.command("check", expected=1)
        self.assertEqual(before, self.snapshot())
        self.assertFalse(any(path.name.startswith(".knowledge-") for path in self.root.iterdir()))

    def test_unowned_index_refused_and_explicit_adoption_preserves_unique_backup(self):
        self.page()
        homepage = self.write("index.html", "<html><body>Original homepage</body></html>")
        original = homepage.read_bytes()
        self.assertIn("unowned-index", self.codes(self.command("rebuild", expected=1)))
        self.assertEqual(homepage.read_bytes(), original)
        self.assertFalse((self.root / "knowledge-catalog.json").exists())
        self.write("index.html.knowledge-backup.bak", "Earlier backup")
        result = self.command("rebuild", "--adopt-index")
        self.assertEqual(result["index_backup"], "index.html.knowledge-backup-2.bak")
        self.assertEqual((self.root / result["index_backup"]).read_bytes(), original)
        self.assertEqual((self.root / "index.html.knowledge-backup.bak").read_text(), "Earlier backup")
        self.assertEqual(self.catalog()["documents"][0]["path"], "guide.html")
        self.command("check")
        self.assertNotIn("index_backup", self.command("rebuild"))

    def test_atomic_replace_failure_preserves_existing_file_and_removes_temp(self):
        target = self.write("existing.json", "original")
        with mock.patch.object(knowledge.os, "replace", side_effect=OSError("Synthetic write failure")):
            with self.assertRaises(OSError):
                knowledge.atomic_write(target, "replacement")
        self.assertEqual(target.read_text(), "original")
        self.assertFalse(list(self.root.glob(".knowledge-*.tmp")))

    def test_empty_document_can_still_be_found_by_title(self):
        self.write("empty.html", "<html><head><title>Empty reference</title></head><body></body></html>")
        self.command("rebuild")
        self.assertEqual(len(self.command("search", "Empty reference")["results"]), 1)

    def test_search_and_terms_limit_and_deterministic_order(self):
        self.page("b.html", "Alpha beta")
        self.page("a.html", "Alpha beta")
        self.page("other.html", "Alpha only")
        self.command("rebuild")
        self.assertEqual([item["path"] for item in self.command("search", "ALPHA beta")["results"]], ["a.html", "b.html"])
        self.assertEqual(len(self.command("search", "Alpha", "--limit", "1")["results"]), 1)
        self.assertEqual(self.command("search", "  ")["results"], [])

    def test_diagnostics_are_bounded_with_exact_counts(self):
        self.page(extra="".join('<a href="missing-' + str(number) + '.html">Broken</a>' for number in range(35)))
        result = self.command("rebuild", expected=1)
        self.assertEqual(len(result["errors"]), 20)
        self.assertEqual(result["error_count"], 35)
        self.assertEqual(result["error_counts"], {"missing-target": 35})

    def test_real_cli_subcommand_before_root_and_invalid_limit(self):
        self.page()
        process = subprocess.run([sys.executable, "-B", str(SCRIPT), "rebuild", "--root", str(self.root)],
                                 capture_output=True, text=True, check=False)
        self.assertEqual(process.returncode, 0, process.stdout + process.stderr)
        self.assertTrue(json.loads(process.stdout)["ok"])
        process = subprocess.run([sys.executable, "-B", str(SCRIPT), "search", "Archive", "--root", str(self.root), "--limit", "0"],
                                 capture_output=True, text=True, check=False)
        self.assertEqual(process.returncode, 2)
        self.assertIn("must be at least 1", process.stderr)


if __name__ == "__main__":
    unittest.main()
