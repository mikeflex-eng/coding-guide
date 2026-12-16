#!/usr/bin/env python3
"""Build and inspect an offline HTML archive using only the Python standard library.

Sidecars are named <page>.html.meta.json (or <page>.htm.meta.json). Supported keys:
id, title, topic, status, sources (a list of strings), code_revision, last_verified
(an ISO date/datetime or "unknown"), and generator (a path or URL, never a command).
Missing status is "unknown"; missing provenance is null, never inferred from mtime.
Search reads the live public documents, not a possibly stale generated search file.
"""

import argparse
import datetime
import hashlib
import html
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import sys
import tempfile
from urllib.parse import quote, unquote, urlsplit


DEFAULT_ROOT = Path("/Users/mike/workspace/files")
MARKER = "<!-- coding-knowledge:generated:v1 -->"
OUTPUTS = ("knowledge-catalog.json", "knowledge-search.json", "index.html")
STATUSES = {"reference", "current", "proposal", "historical", "discussion"}
META_KEYS = {"id", "title", "topic", "status", "sources", "code_revision", "last_verified", "generator"}
EXCLUDED_DIRS = {
    "private", "source", "sources", "src", "backup", "backups", "vendor", "node_modules",
    "check", "checks", "check-output", "check-results", "test", "tests", "test-output", "test-outputs",
    "test-results", "playwright-report", "coverage", "__pycache__", "artifacts",
}
BLOCKS = {
    "address", "article", "aside", "blockquote", "br", "caption", "dd", "details", "div",
    "dl", "dt", "fieldset", "figcaption", "figure", "footer", "form", "h1", "h2", "h3",
    "h4", "h5", "h6", "header", "hr", "li", "main", "nav", "ol", "p", "pre", "section",
    "summary", "table", "tbody", "td", "th", "thead", "tr", "ul", "text", "title",
}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
HEADINGS = {"h1", "h2", "h3", "h4", "h5", "h6"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def normalize(text):
    return " ".join(text.split())


def json_text(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n"


def issue(items, code, path, message):
    value = {"code": code, "path": str(path), "message": normalize(message)[:500]}
    if value not in items:
        items.append(value)


def excluded_directory(name):
    name = name.casefold()
    return (name.startswith((".", "_private", "_checks", "_test", "private-", "private_", "backup-", "backups-", "backup_", "backups_"))
            or name.lstrip("_") in EXCLUDED_DIRS
            or name.endswith(("-src", ".bak", ".backup", "-backup", "_backup", "-backups", ".old")))


def excluded_file(name):
    lowered = name.casefold()
    return (name.startswith(".") or lowered.endswith(("~", ".bak", ".backup"))
            or any(part in lowered for part in (".bak.", ".backup.", "-backup.", "_backup.")))


def has_symlink(path, root):
    """Do not resolve first: even an in-root symlink must not be followed."""
    if not path.is_relative_to(root):
        return False
    current = root
    for part in path.relative_to(root).parts:
        current = current / part
        if current.is_symlink():
            return True
    return False


def srcset_urls(value):
    """Read URL candidates while leaving commas inside data URLs intact."""
    position = 0
    while position < len(value):
        while position < len(value) and (value[position].isspace() or value[position] == ","):
            position += 1
        start = position
        is_data = value[position:position + 5].casefold() == "data:"
        while position < len(value) and not value[position].isspace() and (is_data or value[position] != ","):
            position += 1
        candidate = value[start:position]
        if candidate:
            yield candidate.rstrip(",") if is_data else candidate
        if candidate.endswith(","):
            continue
        while position < len(value) and value[position] != ",":
            position += 1
        if position < len(value):
            position += 1


class PageParser(HTMLParser):
    """Extract text and real anchors without interpreting or executing HTML."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.ids = set()
        self.duplicates = set()
        self.links = []
        self.sections = [{"anchor": None, "heading": "", "parts": []}]
        self.head_title = []
        self.heading_parts = None
        self.heading_tag = None
        self.first_heading = ""
        self.malformed = False

    def hidden(self):
        return any(tag in {"head", "script", "style"} for tag, _ in self.stack)

    def append(self, text):
        if not self.hidden():
            self.sections[-1]["parts"].append(text)
            if self.heading_parts is not None:
                self.heading_parts.append(text)

    def finish_heading(self):
        if self.heading_parts is not None:
            title = normalize("".join(self.heading_parts))
            self.sections[-1]["heading"] = title
            if not self.first_heading:
                self.first_heading = title
            self.heading_parts = None
            self.heading_tag = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        anchor = attrs.get("id") or (attrs.get("name") if tag == "a" else None)
        for value in {attrs.get("id"), attrs.get("name") if tag == "a" else None} - {None, ""}:
            if value in self.ids:
                self.duplicates.add(value)
            self.ids.add(value)
        for key in ("href", "xlink:href", "src", "poster"):
            if attrs.get(key) is not None:
                self.links.append((tag, key, attrs[key]))
        if tag == "object" and attrs.get("data"):
            self.links.append((tag, "data", attrs["data"]))
        if attrs.get("srcset"):
            for candidate in srcset_urls(attrs["srcset"]):
                self.links.append((tag, "srcset", candidate))
        visible = not self.hidden() and tag not in {"head", "script", "style"}
        if tag in HEADINGS and visible:
            self.finish_heading()
            parent_anchor = next((value for _, value in reversed(self.stack) if value), None)
            self.sections.append({"anchor": anchor or parent_anchor, "heading": "", "parts": []})
            self.heading_parts = []
            self.heading_tag = tag
        elif anchor and visible and self.heading_parts is None and tag in {"section", "article", "div", "p", "figure", "details"}:
            self.sections.append({"anchor": anchor, "heading": "", "parts": []})
        elif anchor and visible and self.heading_parts is not None and not self.sections[-1]["anchor"]:
            self.sections[-1]["anchor"] = anchor
        if tag in BLOCKS:
            self.append("\n")
        if tag not in VOID:
            self.stack.append((tag, anchor))
        if visible:
            # Native browser tooltips and image alternatives carry useful prose too.
            for key in ("title", "alt", "aria-label"):
                if attrs.get(key):
                    self.append(" " + attrs[key] + " ")

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == self.heading_tag:
            self.finish_heading()
        if tag in BLOCKS:
            self.append("\n")
        matches = [i for i, (value, _) in enumerate(self.stack) if value == tag]
        if matches:
            del self.stack[matches[-1]:]
        elif tag not in VOID:
            self.malformed = True

    def handle_data(self, data):
        if any(tag == "head" for tag, _ in self.stack) and self.stack and self.stack[-1][0] == "title":
            self.head_title.append(data)
        self.append(data)

    def result(self):
        self.close()
        self.finish_heading()
        return [{"anchor": item["anchor"], "heading": item["heading"], "text": normalize("".join(item["parts"]))}
                for item in self.sections if normalize("".join(item["parts"]))]


def parse_page(text):
    parser = PageParser()
    parser.feed(text)
    sections = parser.result()
    return parser, sections


def duplicate_safe_object(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise ValueError("Duplicate JSON key: " + key)
        value[key] = item
    return value


def read_metadata(path, root, errors):
    relative = path.relative_to(root).as_posix()
    if path.is_symlink():
        issue(errors, "symlink", relative, "Metadata symlinks are not read.")
        return {}, None
    if not path.exists():
        return {}, None
    if not path.is_file():
        issue(errors, "metadata", relative, "Metadata must be a regular file.")
        return {}, None
    try:
        raw = path.read_bytes()
        metadata = json.loads(raw.decode("utf-8"), object_pairs_hook=duplicate_safe_object)
        if not isinstance(metadata, dict):
            raise ValueError("Metadata must be a JSON object.")
        unknown = sorted(set(metadata) - META_KEYS)
        if unknown:
            raise ValueError("Unknown metadata keys: " + ", ".join(unknown))
        for key in META_KEYS - {"sources"}:
            if key in metadata and metadata[key] is not None:
                if not isinstance(metadata[key], str) or not metadata[key].strip():
                    raise ValueError(key + " must be a nonempty string.")
            elif key in metadata and key in {"id", "title", "topic", "status"}:
                raise ValueError(key + " cannot be null.")
        if "status" in metadata and metadata["status"] not in STATUSES:
            raise ValueError("Invalid status; use reference, current, proposal, historical, or discussion.")
        if "sources" in metadata and (not isinstance(metadata["sources"], list)
                or any(not isinstance(value, str) or not value.strip() for value in metadata["sources"])):
            raise ValueError("sources must be a list of nonempty strings.")
        verified = metadata.get("last_verified")
        if verified and verified != "unknown":
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", verified):
                datetime.date.fromisoformat(verified)
            else:
                if "T" not in verified:
                    raise ValueError("last_verified must be an ISO date/datetime or unknown.")
                datetime.datetime.fromisoformat(verified.replace("Z", "+00:00"))
        return metadata, digest(raw)
    except (OSError, UnicodeError, ValueError) as exc:
        issue(errors, "metadata", relative, str(exc))
        return {}, None


def discover(root, errors, warnings):
    files = []

    def walk_error(exc):
        issue(errors, "read", str(exc.filename), str(exc))

    for directory, dirs, names in os.walk(root, followlinks=False, onerror=walk_error):
        parent = Path(directory)
        kept = []
        for name in sorted(dirs):
            path = parent / name
            if path.is_symlink():
                issue(warnings, "symlink-skipped", path.relative_to(root), "Directory symlink excluded.")
            elif not excluded_directory(name):
                kept.append(name)
        dirs[:] = kept
        for name in sorted(names):
            path = parent / name
            relative = path.relative_to(root).as_posix()
            if path.is_symlink():
                issue(warnings, "symlink-skipped", relative, "File symlink excluded.")
                continue
            if (path.suffix.casefold() in {".html", ".htm"} and relative.casefold() != "index.html"
                    and not excluded_file(name)):
                if path.is_file():
                    files.append(path)
                else:
                    issue(warnings, "special-file-skipped", relative, "Only regular HTML files are read.")
    return sorted(files, key=lambda path: path.relative_to(root).as_posix())


def document_url(path, anchor=None):
    url = quote(path, safe="/")
    return url + ("#" + quote(anchor, safe="") if anchor else "")


def collect(root):
    errors, warnings, documents, sections, pages = [], [], [], [], {}
    identities = {}
    for path in discover(root, errors, warnings):
        relative = path.relative_to(root).as_posix()
        try:
            raw = path.read_bytes()
            parser, extracted = parse_page(raw.decode("utf-8-sig"))
        except (OSError, UnicodeError, ValueError, AssertionError) as exc:
            issue(errors, "html-read", relative, str(exc))
            continue
        metadata, metadata_hash = read_metadata(path.with_name(path.name + ".meta.json"), root, errors)
        title = metadata.get("title") or normalize("".join(parser.head_title)) or parser.first_heading or path.stem
        topic = metadata.get("topic") or (path.parent.relative_to(root).as_posix() if path.parent != root else "Uncategorized")
        identity = metadata.get("id") or "path:" + relative
        if identity in identities:
            issue(errors, "duplicate-id", relative, "Document id also used by " + identities[identity])
        identities[identity] = relative
        document = {
            "id": identity, "path": relative, "url": document_url(relative), "title": title,
            "topic": topic, "status": metadata.get("status", "unknown"),
            "sources": metadata.get("sources", []), "code_revision": metadata.get("code_revision"),
            "last_verified": metadata.get("last_verified"), "generator": metadata.get("generator"),
            "sha256": digest(raw), "metadata_sha256": metadata_hash,
        }
        documents.append(document)
        pages[relative] = parser
        for position, section in enumerate(extracted or [{"anchor": None, "heading": "", "text": ""}]):
            sections.append(dict(section, document_id=identity, path=relative, title=title,
                                 url=document_url(relative, section["anchor"]), position=position))
        for anchor in sorted(parser.duplicates):
            issue(warnings, "duplicate-anchor", relative, "Duplicate HTML anchor: " + anchor)
        if parser.malformed:
            issue(warnings, "legacy-html", relative, "Unmatched closing tags; HTMLParser recovery was used.")
    return {"version": 1, "documents": documents}, {"version": 1, "sections": sections}, pages, errors, warnings


def safe_inline_json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).replace(
        "&", "\\u0026").replace("<", "\\u003c").replace(">", "\\u003e").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")


PORTAL = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<title>Knowledge archive</title>
<style>
:root{color-scheme:light dark;--bg:#fafaf8;--fg:#202328;--muted:#555c64;--line:#d7dadf;--link:#174e9b;--mark:#ffdf80}
@media(prefers-color-scheme:dark){:root{--bg:#181b20;--fg:#edf0f4;--muted:#bac1cc;--line:#444b56;--link:#9fc4ff;--mark:#644c08}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.55 system-ui,sans-serif}
main{max-width:960px;margin:auto;padding:32px 22px 70px}h1{margin-bottom:4px}h2{font-size:1.2rem;margin-top:28px}
a{color:var(--link);overflow-wrap:anywhere}a:focus-visible,input:focus-visible{outline:3px solid var(--link);outline-offset:4px}
label{display:block;font-weight:600;margin-top:24px}input{width:100%;padding:12px;font:inherit;color:inherit;background:var(--bg);border:1px solid var(--line);border-radius:5px}
.hint,.meta,#result-count{color:var(--muted);font-size:.9rem}.hint{margin-top:6px}ul{padding:0;list-style:none}li{padding:14px 0;border-bottom:1px solid var(--line)}
.title{font-weight:600}.snippet{margin:7px 0 0;white-space:pre-wrap;overflow-wrap:anywhere}mark{background:var(--mark);color:var(--fg)}details{font-size:.9rem}summary{cursor:pointer}
</style>
</head>
<body><main>
<h1>Knowledge archive</h1>
<p class="hint">Local HTML documents. Status and verification are explicit metadata, not inferred freshness.</p>
<label for="search">Search all document text</label>
<input id="search" type="search" autocomplete="off" placeholder="Words or a phrase fragment" aria-controls="results" aria-describedby="search-help">
<p class="hint" id="search-help">All terms must match. Includes SVG labels and tooltips. / focuses search; Down/Up selects links; Enter opens; Escape clears.</p>
<p id="result-count" role="status" aria-live="polite"></p>
<div id="results">__FALLBACK__</div>
<noscript><p>Enable JavaScript for full-text search. Document links above work without it.</p></noscript>
<script id="knowledge-data" type="application/json">__DATA__</script>
<script>
'use strict';
const data=JSON.parse(document.getElementById('knowledge-data').textContent);
const documents=data.catalog.documents, sections=data.search.sections;
const byId=new Map(documents.map(doc=>[doc.id,doc]));
const input=document.getElementById('search'), results=document.getElementById('results'), count=document.getElementById('result-count');
const lower=value=>value.toLowerCase();
const indexed=sections.map(section=>({section,haystack:lower(section.title+' '+byId.get(section.document_id).topic+' '+section.heading+' '+section.text)}));
function element(tag,text,className){const node=document.createElement(tag);if(text!==undefined)node.textContent=text;if(className)node.className=className;return node;}
function highlight(node,text,terms){
  if(!terms.length){node.textContent=text;return;}
  const folded=lower(text);let position=0;
  while(position<text.length){let start=-1,length=0;
    for(const term of terms){const at=folded.indexOf(term,position);if(at>=0&&(start<0||at<start)){start=at;length=term.length;}}
    if(start<0){node.append(document.createTextNode(text.slice(position)));break;}
    node.append(document.createTextNode(text.slice(position,start)));node.append(element('mark',text.slice(start,start+length)));position=start+length;
  }
}
function metadata(node,doc){
  node.append(element('div',doc.status+' · '+doc.topic+' · Verified: '+(doc.last_verified||'unknown'),'meta'));
  if(doc.sources.length||doc.code_revision||doc.generator){const detail=element('details');detail.append(element('summary','Provenance'));
    detail.append(element('p','Revision: '+(doc.code_revision||'unknown')+' · Generator: '+(doc.generator||'unknown')));
    for(const source of doc.sources)detail.append(element('p',source));node.append(detail);}
}
function link(node,text,url,terms){const anchor=element('a',undefined,'title');anchor.setAttribute('href',url);highlight(anchor,text,terms);node.append(anchor);}
function render(){
  const terms=lower(input.value.trim()).split(/\s+/u).filter(Boolean);results.replaceChildren();
  if(!terms.length){const groups=new Map();for(const doc of documents){if(!groups.has(doc.topic))groups.set(doc.topic,[]);groups.get(doc.topic).push(doc);}
    for(const topic of [...groups.keys()].sort()){results.append(element('h2',topic));const list=element('ul');
      for(const doc of groups.get(topic)){const item=element('li');link(item,doc.title,doc.url,[]);metadata(item,doc);list.append(item);}results.append(list);}
    count.textContent=documents.length+' documents. Search includes full extracted text; source pages are unchanged.';return;
  }
  const matches=indexed.filter(item=>terms.every(term=>item.haystack.includes(term))).map(item=>{
    const s=item.section;let score=0;for(const term of terms){if(lower(s.title).includes(term))score+=8;if(lower(s.heading).includes(term))score+=4;if(lower(s.text).includes(term))score++;}
    return {section:s,score};
  }).sort((a,b)=>b.score-a.score||(a.section.path<b.section.path?-1:a.section.path>b.section.path?1:a.section.position-b.section.position));
  count.textContent=matches.length+' matching sections'+(matches.length>100?' (showing first 100; refine the query)':'')+'.';
  const list=element('ul');for(const {section} of matches.slice(0,100)){const doc=byId.get(section.document_id),item=element('li');
    link(item,doc.title+(section.heading?' — '+section.heading:''),section.url,terms);metadata(item,doc);
    const folded=lower(section.text);let at=section.text.length;for(const term of terms){const index=folded.indexOf(term);if(index>=0)at=Math.min(at,index);}
    const start=Math.max(0,at-90),end=Math.min(section.text.length,start+340),snippet=element('p',undefined,'snippet');
    highlight(snippet,(start?'…':'')+section.text.slice(start,end)+(end<section.text.length?'…':''),terms);item.append(snippet);list.append(item);
  }results.append(list);
}
input.addEventListener('input',render);
document.addEventListener('keydown',event=>{
  const typing=/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName)||document.activeElement.isContentEditable;
  if(event.key==='/'&&!typing){event.preventDefault();input.focus();return;}
  if(event.key==='Escape'){input.value='';render();input.focus();return;}
  if(event.altKey||event.ctrlKey||event.metaKey)return;
  const links=[...results.querySelectorAll('a')],current=links.indexOf(document.activeElement);
  if((event.key==='ArrowDown'||event.key==='ArrowUp')&&(document.activeElement===input||current>=0)&&links.length){
    event.preventDefault();const direction=event.key==='ArrowDown'?1:-1;
    links[(current<0?(direction>0?0:links.length-1):(current+direction+links.length)%links.length)].focus();
  }else if(event.key==='Enter'&&document.activeElement===input&&links.length){event.preventDefault();links[0].click();}
});
render();
</script>
</main></body></html>
'''


def render_portal(catalog, search):
    groups = {}
    for document in catalog["documents"]:
        groups.setdefault(document["topic"], []).append(document)
    fallback = []
    for topic in sorted(groups):
        fallback.append("<h2>" + html.escape(topic) + "</h2><ul>")
        for doc in groups[topic]:
            fallback.append('<li><a href="' + html.escape(doc["url"], quote=True) + '">' + html.escape(doc["title"])
                            + '</a><div class="meta">' + html.escape(doc["status"]) + ' · Verified: '
                            + html.escape(doc["last_verified"] or "unknown") + '</div></li>')
        fallback.append("</ul>")
    # Split the template first, so source text can never act as a template token.
    before, rest = PORTAL.split("__FALLBACK__", 1)
    middle, after = rest.split("__DATA__", 1)
    page = before + "".join(fallback) + middle + safe_inline_json({"catalog": catalog, "search": search}) + after
    return MARKER + "\n" + page


def resolve_link(root, owner, tag, attribute, value, pages, errors, warnings):
    if not value.strip():
        return
    try:
        url = urlsplit(value.strip())
        scheme = url.scheme.casefold()
        # Obfuscated executable hrefs are unsafe too, even if a browser treats some as paths.
        compact = re.sub(r"[\x00-\x20\x7f]+", "", unquote(value)).casefold()
        if compact.startswith(("javascript:", "vbscript:")) or (attribute.endswith("href") and compact.startswith("data:")):
            issue(errors, "unsafe-url", owner, "Executable URL is not allowed: " + value)
            return
        if scheme and scheme != "file":
            if scheme not in {"https", "http", "mailto", "tel", "data"}:
                issue(warnings, "external-scheme", owner, "Unverified URL scheme: " + scheme)
            return
        if url.netloc and scheme != "file":
            diagnostics = warnings if tag == "a" and attribute == "href" else errors
            issue(diagnostics, "external-file", owner, "Protocol-relative file host is not inspected: " + value)
            return
        if scheme == "file" and url.netloc not in {"", "localhost"}:
            diagnostics = warnings if tag == "a" and attribute == "href" else errors
            issue(diagnostics, "external-file", owner, "External file host is not inspected: " + value)
            return
        decoded = unquote(url.path)
        if "\x00" in decoded or "\\" in decoded:
            issue(errors, "unsafe-path", owner, "NUL or backslash in local URL: " + value)
            return
        base = root / owner
        target = Path(decoded) if decoded.startswith("/") else base.parent / decoded if decoded else base
        target = Path(os.path.abspath(target))
        if not target.is_relative_to(root):
            if scheme == "file" and tag == "a" and attribute == "href":
                issue(warnings, "external-file", owner, "External file citation is not inspected: " + value)
            else:
                issue(errors, "root-escape", owner, "Local URL escapes archive root: " + value)
            return
        if has_symlink(target, root):
            issue(errors, "symlink-link", owner, "Local URL uses a symlink: " + value)
            return
        if target.is_dir():
            target = target / "index.html"
            if has_symlink(target, root):
                issue(errors, "symlink-link", owner, "Directory index uses a symlink: " + value)
                return
        relative = target.relative_to(root).as_posix()
        if relative not in pages and not target.is_file():
            issue(errors, "missing-target", owner, "Local target does not exist: " + value)
            return
        anchor = unquote(url.fragment)
        if anchor and relative in pages and anchor not in pages[relative].ids:
            issue(errors, "missing-anchor", owner, "Anchor does not exist: " + value)
        elif anchor and target.suffix.casefold() in {".html", ".htm"} and relative not in pages:
            issue(warnings, "unindexed-anchor", owner, "Anchor in excluded HTML is not inspected: " + value)
        if tag == "base":
            issue(warnings, "base-href", owner, "HTML base href is not applied; archive links must be document-relative.")
    except (ValueError, OSError) as exc:
        issue(errors, "invalid-url", owner, str(exc) + ": " + value)


def validate_generator(root, document, errors, warnings):
    value = document["generator"]
    if not value:
        return
    owner = document["path"]
    try:
        url = urlsplit(value)
        if url.scheme not in {"", "file"} or url.netloc not in {"", "localhost"}:
            issue(warnings, "external-generator", owner, "Generator outside archive is not verified: " + value)
            return
        raw_path = unquote(url.path)
        path = Path(raw_path)
        # Generator paths are archive-root-relative, not page-relative.
        target = Path(os.path.abspath(path if path.is_absolute() else root / path))
        if not target.is_relative_to(root):
            issue(warnings, "external-generator", owner, "Generator outside archive is not verified: " + value)
        elif has_symlink(target, root):
            issue(errors, "generator-symlink", owner, "Generator symlinks are not followed: " + value)
        elif not target.is_file():
            issue(errors, "missing-generator", owner, "Generator does not exist: " + value)
    except (ValueError, OSError) as exc:
        issue(errors, "invalid-generator", owner, str(exc))


def build(root, validate=True):
    catalog, search, pages, errors, warnings = collect(root)
    portal = render_portal(catalog, search)
    if validate:
        generated, _ = parse_page(portal)
        pages["index.html"] = generated
        for owner, page in pages.items():
            for tag, attribute, value in page.links:
                resolve_link(root, owner, tag, attribute, value, pages, errors, warnings)
        for section in search["sections"]:
            resolve_link(root, "index.html", "a", "href", section["url"], pages, errors, warnings)
        for document in catalog["documents"]:
            validate_generator(root, document, errors, warnings)
    outputs = {"knowledge-catalog.json": json_text(catalog), "knowledge-search.json": json_text(search), "index.html": portal}
    return catalog, search, outputs, errors, warnings


def output_safety(root, errors, adopt=False):
    for name in OUTPUTS:
        path = root / name
        if path.is_symlink():
            issue(errors, "output-symlink", name, "Generated output cannot be a symlink.")
        elif path.exists() and not path.is_file():
            issue(errors, "output-type", name, "Generated output must be a regular file.")
    index = root / "index.html"
    if index.is_file() and not index.is_symlink():
        try:
            owned = index.read_bytes().startswith((MARKER + "\n").encode("utf-8"))
            if not owned and not adopt:
                issue(errors, "unowned-index", "index.html", "Existing homepage is not tool-owned. Rename it, or use rebuild --adopt-index to preserve a backup.")
            return owned
        except OSError as exc:
            issue(errors, "index-read", "index.html", str(exc))
    return False


def atomic_write(path, content):
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n", dir=path.parent,
                                         prefix=".knowledge-", suffix=".tmp", delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def preserve_index(root):
    index = root / "index.html"
    raw = index.read_bytes()
    number = 1
    while True:
        name = "index.html.knowledge-backup" + ("-" + str(number) if number > 1 else "") + ".bak"
        try:
            with (root / name).open("xb") as handle:
                handle.write(raw)
                handle.flush()
                os.fsync(handle.fileno())
            return name
        except FileExistsError:
            number += 1


def snippet(text, terms, length=300):
    folded = text.casefold()
    positions = [folded.find(term) for term in terms if term in folded]
    start = max(0, (min(positions) if positions else 0) - 80)
    end = min(len(text), start + length)
    return ("…" if start else "") + text[start:end] + ("…" if end < len(text) else "")


def search_sections(catalog, search, query, limit):
    terms = query.casefold().split()
    if not terms:
        return []
    documents = {document["id"]: document for document in catalog["documents"]}
    results = []
    for section in search["sections"]:
        document = documents[section["document_id"]]
        title, heading, text = (section[key].casefold() for key in ("title", "heading", "text"))
        haystack = " ".join((title, document["topic"].casefold(), heading, text))
        if not all(term in haystack for term in terms):
            continue
        score = sum(8 * (term in title) + 4 * (term in heading) + (term in text) for term in terms)
        results.append({"id": document["id"], "path": document["path"], "title": document["title"],
                        "url": section["url"], "heading": section["heading"], "anchor": section["anchor"],
                        "status": document["status"], "last_verified": document["last_verified"],
                        "snippet": snippet(section["text"], terms), "score": score, "position": section["position"]})
    results.sort(key=lambda result: (-result["score"], result["path"], result["position"]))
    for result in results:
        del result["position"]
    return results[:limit]


def stale_outputs(root, outputs, diagnostics):
    for name, expected in outputs.items():
        path = root / name
        if path.is_symlink():
            issue(diagnostics, "stale-output", name, "Generated output is a symlink and was not read; run rebuild after removing it.")
        elif path.exists() and not path.is_file():
            issue(diagnostics, "stale-output", name, "Generated output is not a regular file.")
        elif not path.exists():
            issue(diagnostics, "stale-output", name, "Generated output is missing; run rebuild.")
        elif path.read_bytes() != expected.encode("utf-8"):
            issue(diagnostics, "stale-output", name, "Generated output is stale or modified; run rebuild.")


def summarize_diagnostics(result):
    # Keep CLI diagnostics bounded even for a large legacy archive. Totals are exact.
    for key in ("errors", "warnings"):
        items = result[key]
        counts = {}
        for item in items:
            counts[item["code"]] = counts.get(item["code"], 0) + 1
        result[key[:-1] + "_count"] = len(items)
        result[key[:-1] + "_counts"] = counts
        result[key] = items[:20]
    return result


def positive_int(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return number


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("rebuild", "check", "search"):
        command = commands.add_parser(name)
        command.add_argument("--root", type=Path, default=DEFAULT_ROOT, help="archive directory (default: %(default)s)")
        if name == "rebuild":
            command.add_argument("--adopt-index", action="store_true", help="back up an unrelated root index.html before replacing it")
        if name == "search":
            command.add_argument("query", help="case-insensitive substring terms; all terms must match")
            command.add_argument("--limit", type=positive_int, default=20)
    args = parser.parse_args(argv)
    try:
        if args.root.is_symlink():
            raise ValueError("Archive root must not be a symlink.")
        root = args.root.resolve(strict=True)
        if not root.is_dir():
            raise ValueError("Archive root must be an existing directory.")
        catalog, search, outputs, errors, warnings = build(root, validate=args.command != "search")
        result = {"command": args.command, "documents": len(catalog["documents"]), "errors": errors, "warnings": warnings}
        if args.command == "search":
            stale_outputs(root, outputs, warnings)
            result.update(query=args.query, results=search_sections(catalog, search, args.query, args.limit))
        else:
            owned = output_safety(root, errors, adopt=args.command == "rebuild" and args.adopt_index)
            if args.command == "check":
                stale_outputs(root, outputs, errors)
            elif not errors:
                if not owned and (root / "index.html").exists():
                    result["index_backup"] = preserve_index(root)
                for name, content in outputs.items():
                    atomic_write(root / name, content)
                result["outputs"] = list(OUTPUTS)
        result["ok"] = not errors
        print(json_text(summarize_diagnostics(result)), end="")
        return 1 if errors else 0
    except (OSError, ValueError) as exc:
        errors = []
        issue(errors, "operation", str(args.root), str(exc))
        print(json_text(summarize_diagnostics({"command": args.command, "ok": False, "errors": errors, "warnings": []})), end="")
        return 1


if __name__ == "__main__":
    sys.exit(main())
