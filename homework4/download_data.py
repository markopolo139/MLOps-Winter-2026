"""
Downloads the official KhronosGroup/Vulkan-Docs archive and builds a clean,
structured Markdown corpus of individual Vulkan extensions (`VK_*.md`)
enriched with exact metadata parsed from `xml/vk.xml`.
"""

from __future__ import annotations

import argparse
import json
import re
import tarfile
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import httpx

HW4_DIR = Path(__file__).resolve().parent
DATA_DIR = HW4_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
DOCS_DIR = DATA_DIR / "documents"
TARBALL_PATH = RAW_DIR / "vulkan-docs.tar.gz"
VULKAN_DOCS_URL = "https://github.com/KhronosGroup/Vulkan-Docs/archive/refs/heads/main.tar.gz"

INLINE_MACRO_RE = re.compile(
    r"\b(?:sname|slink|tname|tlink|fname|flink|ename|elink|pname|dname|basetype|apiext|code|etext):([A-Za-z0-9_.*\[\]-]+)"
)
NORMATIVE_RE = re.compile(
    r"\b(can|cannot|must|mustnot|may|should|shouldnot|shall|required|optional):"
)
REFPAGE_LINE_RE = re.compile(r"^\s*\[open,refpage=.*\]\s*$")
XREF_LABEL_RE = re.compile(r"<<[^,>]+,([^>]+)>>")
XREF_PLAIN_RE = re.compile(r"<<([^>]+)>>")
ANCHOR_LINE_RE = re.compile(r"^\s*\[\[[^\]]+\]\]\s*$")
DIRECTIVE_RE = re.compile(r"^\s*(?:ifdef|ifndef|endif|ifeval|include)::.*$")
COMMENT_LINE_RE = re.compile(r"^\s*//.*$")
ATTR_LINE_RE = re.compile(r"^\s*:[A-Za-z0-9_-]+:.*$")


def download_archive(url: str, dest: Path, force: bool = False) -> Path:
    """Downloads the Vulkan-Docs tarball if not already cached locally."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and not force:
        print(f"Using cached archive at {dest} ({dest.stat().st_size / (1024 * 1024):.2f} MiB)")
        return dest

    print(f"Downloading {url} -> {dest} ...", flush=True)
    with httpx.Client(follow_redirects=True, timeout=180.0) as client:
        with client.stream("GET", url) as resp:
            resp.raise_for_status()
            tmp_dest = dest.with_suffix(".tmp")
            downloaded = 0
            with open(tmp_dest, "wb") as f:
                for chunk in resp.iter_bytes(chunk_size=1024 * 256):
                    f.write(chunk)
                    downloaded += len(chunk)
            tmp_dest.replace(dest)
    print(f"Downloaded {downloaded / (1024 * 1024):.2f} MiB", flush=True)
    return dest


def parse_vk_xml(xml_bytes: bytes) -> dict[str, dict[str, Any]]:
    """Parses `<extensions>` entries and introduced API symbols from `xml/vk.xml`."""
    root = ET.fromstring(xml_bytes)
    extensions_elem = root.find("extensions")
    if extensions_elem is None:
        raise ValueError("Could not find <extensions> in vk.xml")

    parsed: dict[str, dict[str, Any]] = {}
    for ext in extensions_elem.findall("extension"):
        name = ext.attrib.get("name", "").strip()
        if not name:
            continue
        supported = ext.attrib.get("supported", "vulkan")
        if supported == "disabled":
            continue

        number_str = ext.attrib.get("number", "")
        number = int(number_str) if number_str.isdigit() else None

        types: list[str] = []
        commands: list[str] = []
        enums: list[str] = []
        seen_types: set[str] = set()
        seen_cmds: set[str] = set()
        seen_enums: set[str] = set()

        for req in ext.findall("require"):
            for t_el in req.findall("type"):
                t_name = t_el.attrib.get("name", "").strip()
                if t_name and t_name not in seen_types:
                    seen_types.add(t_name)
                    types.append(t_name)
            for c_el in req.findall("command"):
                c_name = c_el.attrib.get("name", "").strip()
                if c_name and c_name not in seen_cmds:
                    seen_cmds.add(c_name)
                    commands.append(c_name)
            for e_el in req.findall("enum"):
                e_name = e_el.attrib.get("name", "").strip()
                if e_name and e_name not in seen_enums:
                    seen_enums.add(e_name)
                    enums.append(e_name)

        parsed[name] = {
            "name": name,
            "number": number,
            "type": ext.attrib.get("type", ""),
            "author": ext.attrib.get("author", ""),
            "platform": ext.attrib.get("platform", ""),
            "depends": ext.attrib.get("depends", ""),
            "promotedto": ext.attrib.get("promotedto", ""),
            "deprecatedby": ext.attrib.get("deprecatedby", ""),
            "obsoletedby": ext.attrib.get("obsoletedby", ""),
            "provisional": ext.attrib.get("provisional", "false") == "true",
            "ratified": ext.attrib.get("ratified", ""),
            "contact": ext.attrib.get("contact", ""),
            "supported": supported,
            "types": types,
            "commands": commands,
            "enums": enums,
        }
    return parsed


def clean_asciidoc(raw_text: str) -> str:
    """Converts Vulkan AsciiDoc extension specs into clean, readable Markdown."""
    cleaned_lines: list[str] = []
    for line in raw_text.splitlines():
        if DIRECTIVE_RE.match(line):
            continue
        if ANCHOR_LINE_RE.match(line):
            continue
        if COMMENT_LINE_RE.match(line):
            continue
        if ATTR_LINE_RE.match(line):
            continue

        stripped = line.strip()
        if stripped in {"====", "----", "--", "[NOTE]", "[IMPORTANT]", "[WARNING]"}:
            continue
        if stripped.startswith("[source") and stripped.endswith("]"):
            continue
        if stripped.startswith("[cols=") and stripped.endswith("]"):
            continue
        if REFPAGE_LINE_RE.match(line):
            continue

        # Convert AsciiDoc headings to Markdown headings
        if stripped.startswith("==== "):
            line = "#### " + stripped[5:]
        elif stripped.startswith("=== "):
            line = "### " + stripped[4:]
        elif stripped.startswith("== "):
            line = "## " + stripped[3:]

        line = INLINE_MACRO_RE.sub(r"`\1`", line)
        line = NORMATIVE_RE.sub(lambda m: m.group(1).replace("not", " not"), line)
        line = XREF_LABEL_RE.sub(r"\1", line)
        line = XREF_PLAIN_RE.sub(r"\1", line)
        line = line.replace("{empty}", "")
        cleaned_lines.append(line)

    text = "\n".join(cleaned_lines)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text


def format_extension_document(meta: dict[str, Any], spec_body: str) -> str:
    """Renders structured XML metadata + cleaned AsciiDoc prose into one Markdown doc."""
    lines = [
        f"# {meta['name']}",
        "",
        "## Registry Metadata",
        f"- **Extension Name:** {meta['name']}",
        f"- **Extension Number:** {meta['number'] if meta['number'] is not None else 'N/A'}",
        f"- **Type:** {meta['type'] or 'N/A'}",
        f"- **Author / Vendor:** {meta['author'] or 'N/A'}",
        f"- **Contact:** {meta['contact'] or 'N/A'}",
        f"- **Platform:** {meta['platform'] or 'cross-platform'}",
        f"- **Depends On:** {meta['depends'] or 'None'}",
        f"- **Promoted To:** {meta['promotedto'] or 'None'}",
        f"- **Deprecated By:** {meta['deprecatedby'] or 'None'}",
        f"- **Obsoleted By:** {meta['obsoletedby'] or 'None'}",
        f"- **Provisional:** {'Yes' if meta['provisional'] else 'No'}",
        f"- **Ratified:** {meta['ratified'] or 'N/A'}",
    ]

    if meta["types"]:
        lines.append(f"- **Introduced Types / Structs ({len(meta['types'])}):** {', '.join(meta['types'])}")
    else:
        lines.append("- **Introduced Types / Structs (0):** None")

    if meta["commands"]:
        lines.append(f"- **Introduced Commands ({len(meta['commands'])}):** {', '.join(meta['commands'])}")
    else:
        lines.append("- **Introduced Commands (0):** None")

    if meta["enums"]:
        lines.append(f"- **Introduced Enums / Constants ({len(meta['enums'])}):** {', '.join(meta['enums'])}")
    else:
        lines.append("- **Introduced Enums / Constants (0):** None")

    lines.extend(["", "## Specification Notes", "", spec_body, ""])
    return "\n".join(lines)


def build_corpus(tar_path: Path) -> dict[str, Any]:
    """Extracts `vk.xml` and `appendices/VK_*.adoc` and writes clean Markdown files."""
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    for old_md in DOCS_DIR.glob("*.md"):
        old_md.unlink()

    xml_bytes: bytes | None = None
    adoc_files: dict[str, str] = {}

    with tarfile.open(tar_path, "r:gz") as tf:
        for member in tf.getmembers():
            if not member.isfile():
                continue
            parts = member.name.split("/", 1)
            rel_path = parts[1] if len(parts) == 2 else member.name
            if rel_path == "xml/vk.xml":
                extracted = tf.extractfile(member)
                if extracted is not None:
                    xml_bytes = extracted.read()
            elif rel_path.startswith("appendices/VK_") and rel_path.endswith(".adoc"):
                ext_name = Path(rel_path).stem
                extracted = tf.extractfile(member)
                if extracted is not None:
                    adoc_files[ext_name] = extracted.read().decode("utf-8", errors="replace")

    if xml_bytes is None:
        raise FileNotFoundError("xml/vk.xml was not found in the Vulkan-Docs archive.")

    xml_meta = parse_vk_xml(xml_bytes)

    index_records: list[dict[str, Any]] = []
    total_words = 0
    total_chars = 0

    for ext_name in sorted(adoc_files.keys()):
        if ext_name not in xml_meta:
            continue
        meta = xml_meta[ext_name]
        spec_body = clean_asciidoc(adoc_files[ext_name])
        doc_text = format_extension_document(meta, spec_body)

        out_path = DOCS_DIR / f"{ext_name}.md"
        out_path.write_text(doc_text, encoding="utf-8")

        words = len(doc_text.split())
        chars = len(doc_text)
        total_words += words
        total_chars += chars

        index_records.append(
            {
                "doc_id": ext_name,
                "number": meta["number"],
                "type": meta["type"],
                "author": meta["author"],
                "platform": meta["platform"],
                "depends": meta["depends"],
                "promotedto": meta["promotedto"],
                "deprecatedby": meta["deprecatedby"],
                "obsoletedby": meta["obsoletedby"],
                "provisional": meta["provisional"],
                "ratified": meta["ratified"],
                "contact": meta["contact"],
                "types_count": len(meta["types"]),
                "commands_count": len(meta["commands"]),
                "enums_count": len(meta["enums"]),
                "words": words,
                "chars": chars,
                "file": f"data/documents/{ext_name}.md",
            }
        )

    index_path = DATA_DIR / "documents_index.json"
    index_path.write_text(json.dumps(index_records, indent=2), encoding="utf-8")

    corpus_meta = {
        "source": "KhronosGroup/Vulkan-Docs (appendices/VK_*.adoc + xml/vk.xml)",
        "source_url": VULKAN_DOCS_URL,
        "license": "Apache-2.0",
        "downloaded_at_utc": datetime.now(timezone.utc).isoformat(),
        "total_documents": len(index_records),
        "total_words": total_words,
        "total_chars": total_chars,
        "avg_words_per_doc": round(total_words / len(index_records), 1) if index_records else 0.0,
    }
    meta_path = DATA_DIR / "corpus_meta.json"
    meta_path.write_text(json.dumps(corpus_meta, indent=2), encoding="utf-8")
    return corpus_meta


def main() -> None:
    parser = argparse.ArgumentParser(description="Download and parse Khronos Vulkan extension docs")
    parser.add_argument("--force", action="store_true", help="Re-download Vulkan-Docs archive")
    args = parser.parse_args()

    tar_path = download_archive(VULKAN_DOCS_URL, TARBALL_PATH, force=args.force)
    corpus_meta = build_corpus(tar_path)
    print("\nCorpus built successfully:")
    print(json.dumps(corpus_meta, indent=2))


if __name__ == "__main__":
    main()
