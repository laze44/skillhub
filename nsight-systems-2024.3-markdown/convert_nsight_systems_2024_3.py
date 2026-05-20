#!/usr/bin/env python3
"""Convert NVIDIA Nsight Systems 2024.3 User Guide HTML to Markdown shards.

Uses the local markitdown package for HTML->Markdown conversion, then splits the
single Sphinx page by top-level User Guide sections.
"""
from __future__ import annotations

import io
import json
import re
from copy import copy
from pathlib import Path
from urllib.parse import urljoin, urldefrag

import requests
from bs4 import BeautifulSoup, Tag
from markitdown import MarkItDown, StreamInfo

BASE_URL = "https://archive.docs.nvidia.com/nsight-systems/2024.3/UserGuide/index.html"
# Broken/legacy fragments present in the upstream Sphinx HTML.
ALIAS_TO_ID = {
    "profiling-linux": "profiling-linux-targets-from-the-gui",
    "exporter-sqlite-schema": "sqlite-schema-reference",
}
OUT_DIR = Path(__file__).resolve().parent
SOURCE_DIR = OUT_DIR / "source"
MD_DIR = OUT_DIR / "markdown"
HTML_PATH = SOURCE_DIR / "index.html"


def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = re.sub(r"-+", "-", value).strip("-")
    return value or "section"


def fetch_source() -> None:
    SOURCE_DIR.mkdir(parents=True, exist_ok=True)
    if HTML_PATH.exists() and HTML_PATH.stat().st_size > 0:
        return
    resp = requests.get(BASE_URL, timeout=60, headers={"User-Agent": "Mozilla/5.0"})
    resp.raise_for_status()
    HTML_PATH.write_bytes(resp.content)


def soup_from_source() -> BeautifulSoup:
    fetch_source()
    return BeautifulSoup(HTML_PATH.read_bytes(), "html.parser")


def clean_fragment(fragment: Tag) -> Tag:
    soup = BeautifulSoup(str(fragment), "html.parser")
    for node in soup.select("script, style, a.headerlink"):
        node.decompose()
    for node in soup.select("span.sr-only"):
        node.decompose()

    # Markdownify drops empty HTML anchors/spans. Preserve every non-section
    # Sphinx id by materializing it as escaped literal HTML text; markitdown
    # converts that back to an explicit <a id=...></a> line in Markdown.
    for tag in list(soup.find_all(id=True)):
        if tag.name == "section":
            continue
        anchor_id = tag.get("id")
        marker = soup.new_tag("p")
        marker.string = f'<a id="{anchor_id}"></a>'
        tag.insert_before(marker)

    for tag in soup.find_all(True):
        # Drop common layout-only attributes/classes while preserving ids for anchors.
        if tag.has_attr("class"):
            del tag["class"]
    return soup


def rewrite_links(fragment: Tag, anchor_to_file: dict[str, str] | None = None, current_file: str | None = None) -> None:
    for a in fragment.find_all("a", href=True):
        href = a["href"].strip()
        if not href or href.startswith(("mailto:", "tel:", "javascript:")):
            continue
        href_no_frag, frag = urldefrag(href)
        same_doc = href.startswith("#") or href_no_frag in ("", "index.html", "./index.html", BASE_URL)
        if frag and same_doc and anchor_to_file:
            target_frag = ALIAS_TO_ID.get(frag, frag)
            target_file = anchor_to_file.get(target_frag)
            if target_file:
                if current_file == "__full__":
                    a["href"] = f"#{target_frag}"
                elif current_file and target_file == current_file:
                    a["href"] = f"#{target_frag}"
                else:
                    a["href"] = f"{target_file}#{target_frag}"
                continue
        if href.startswith("#"):
            continue
        a["href"] = urljoin(BASE_URL, href)

    for img in fragment.find_all("img", src=True):
        img["src"] = urljoin(BASE_URL, img["src"])


def shift_heading_levels(fragment: Tag, delta: int) -> None:
    for heading in fragment.find_all(re.compile(r"^h[1-6]$")):
        old = int(heading.name[1])
        new = max(1, min(6, old + delta))
        heading.name = f"h{new}"


def collect_heading_ids(fragment: Tag) -> list[str | None]:
    ids: list[str | None] = []
    for heading in fragment.find_all(re.compile(r"^h[1-6]$")):
        # Sphinx puts the id on the parent section rather than the hN itself.
        parent_id = heading.parent.get("id") if isinstance(heading.parent, Tag) else None
        ids.append(parent_id or heading.get("id"))
    return ids


def insert_explicit_anchors(markdown: str, heading_ids: list[str | None]) -> str:
    out: list[str] = []
    idx = 0
    heading_re = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
    for line in markdown.splitlines():
        if heading_re.match(line) and idx < len(heading_ids):
            anchor = heading_ids[idx]
            idx += 1
            if anchor:
                if out and out[-1].strip():
                    out.append("")
                out.append(f'<a id="{anchor}"></a>')
        out.append(line.rstrip())
    return "\n".join(out).strip() + "\n"


def convert_html_fragment(md: MarkItDown, fragment: Tag, *, anchor_to_file: dict[str, str] | None = None, current_file: str | None = None, heading_delta: int = 0) -> tuple[str, list[str | None]]:
    soup = clean_fragment(fragment)
    rewrite_links(soup, anchor_to_file=anchor_to_file, current_file=current_file)
    if heading_delta:
        shift_heading_levels(soup, heading_delta)
    heading_ids = collect_heading_ids(soup)
    result = md.convert_stream(
        io.BytesIO(str(soup).encode("utf-8")),
        stream_info=StreamInfo(mimetype="text/html", extension=".html", charset="utf-8", url=BASE_URL),
    )
    text = result.markdown
    # Remove remaining Sphinx permalink glyphs if any leaked through.
    text = text.replace("", "")
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = insert_explicit_anchors(text, heading_ids)
    return text, heading_ids


def main() -> None:
    MD_DIR.mkdir(parents=True, exist_ok=True)
    soup = soup_from_source()
    root = soup.select_one("section#user-guide")
    if root is None:
        raise RuntimeError("Could not find section#user-guide in source HTML")

    sections = root.find_all("section", recursive=False)
    anchor_to_file: dict[str, str] = {"user-guide": "00-index.md"}
    section_meta = []
    for i, sec in enumerate(sections, start=1):
        sid = sec.get("id") or f"section-{i:02d}"
        title_tag = sec.find(re.compile(r"^h[1-6]$"), recursive=False)
        title = title_tag.get_text(" ", strip=True).replace("", "").strip() if title_tag else sid
        filename = f"{i:02d}-{slugify(sid)}.md"
        section_meta.append({"index": i, "id": sid, "title": title, "filename": filename})
        for node in sec.find_all(id=True):
            anchor_to_file[node["id"]] = filename
        if sid:
            anchor_to_file[sid] = filename

    md = MarkItDown(enable_plugins=False)

    # Full clean one-file conversion without the Sphinx side nav.
    full_text, _ = convert_html_fragment(md, root, anchor_to_file=anchor_to_file, current_file="__full__", heading_delta=0)
    full_path = MD_DIR / "nsight-systems-2024.3-user-guide.full.md"
    full_path.write_text(full_text, encoding="utf-8")

    # Section shards.
    for meta, sec in zip(section_meta, sections):
        shard_text, heading_ids = convert_html_fragment(
            md,
            sec,
            anchor_to_file=anchor_to_file,
            current_file=meta["filename"],
            heading_delta=-1,
        )
        (MD_DIR / meta["filename"]).write_text(shard_text, encoding="utf-8")
        meta["heading_anchors"] = [x for x in heading_ids if x]
        meta["bytes"] = (MD_DIR / meta["filename"]).stat().st_size
        meta["lines"] = len(shard_text.splitlines())

    index_lines = [
        '<a id="user-guide"></a>',
        "# NVIDIA Nsight Systems 2024.3 User Guide",
        "",
        "Source: https://archive.docs.nvidia.com/nsight-systems/2024.3/UserGuide/index.html",
        "",
        "Converted with the local `markitdown` package from the cleaned Sphinx HTML content. Internal links between split files were rewritten to local Markdown shards, and explicit HTML anchors were inserted before headings to preserve Sphinx anchor IDs.",
        "",
        "## Files",
        "",
    ]
    for meta in section_meta:
        index_lines.append(f"{meta['index']:02d}. [{meta['title']}]({meta['filename']}#{meta['id']})")
    index_lines.append("")
    index_lines.append("## Full document")
    index_lines.append("")
    index_lines.append("- [Single-file Markdown](nsight-systems-2024.3-user-guide.full.md)")
    index_lines.append("")
    (MD_DIR / "00-index.md").write_text("\n".join(index_lines), encoding="utf-8")

    manifest = {
        "source_url": BASE_URL,
        "source_html": str(HTML_PATH.relative_to(OUT_DIR)),
        "output_dir": str(MD_DIR.relative_to(OUT_DIR)),
        "full_markdown": "markdown/nsight-systems-2024.3-user-guide.full.md",
        "index_markdown": "markdown/00-index.md",
        "section_count": len(section_meta),
        "sections": section_meta,
    }
    (OUT_DIR / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"section_count": len(section_meta), "output_dir": str(MD_DIR), "full_markdown_bytes": full_path.stat().st_size}, indent=2))


if __name__ == "__main__":
    main()
