#!/usr/bin/env python3
"""
Extract and organize text from ICC specification PDFs.
"""

import fitz  # PyMuPDF
import re
import os
from pathlib import Path


def clean_text(text: str) -> str:
    """Remove page headers/footers and clean up extracted text."""
    # Remove ICC copyright footers
    text = re.sub(r'© ICC \d+ – All rights reserved\s*', '', text)
    # Remove page numbers like "22" on their own line
    text = re.sub(r'^\d+\s*$', '', text, flags=re.MULTILINE)
    # Remove spec identifiers like "ICC.1:2022"
    text = re.sub(r'^ICC\.\d+:\d+\s*$', '', text, flags=re.MULTILINE)
    # Collapse multiple blank lines
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()


def extract_pdf_text(pdf_path: Path, include_page_markers: bool = True) -> str:
    """Extract all text from a PDF file."""
    doc = fitz.open(pdf_path)
    text_parts = []

    for page_num, page in enumerate(doc, 1):
        text = page.get_text()
        if include_page_markers:
            text_parts.append(f"\n{'='*60}\nPAGE {page_num}\n{'='*60}\n")
        text_parts.append(text)

    doc.close()
    return "".join(text_parts)


def extract_pdf_text_clean(pdf_path: Path) -> str:
    """Extract cleaned text from a PDF file without page markers."""
    doc = fitz.open(pdf_path)
    text_parts = []

    for page in doc:
        text = page.get_text()
        text_parts.append(clean_text(text))
        text_parts.append("\n\n")

    doc.close()
    return "".join(text_parts)


def extract_toc(pdf_path: Path) -> list:
    """Extract table of contents from PDF."""
    doc = fitz.open(pdf_path)
    toc = doc.get_toc()
    doc.close()
    return toc


def parse_sections_from_toc(pdf_path: Path, toc: list) -> dict:
    """Parse text into sections using the PDF's table of contents."""
    doc = fitz.open(pdf_path)
    sections = {}

    for i, (level, title, page_num) in enumerate(toc):
        # Determine page range for this section
        start_page = page_num - 1  # 0-indexed
        if i + 1 < len(toc):
            end_page = toc[i + 1][2] - 1
        else:
            end_page = len(doc) - 1

        # Extract text from relevant pages
        text_parts = []
        for p in range(start_page, min(end_page + 1, len(doc))):
            page_text = doc[p].get_text()
            text_parts.append(clean_text(page_text))

        content = "\n\n".join(text_parts)

        # Create a section number from the title if it starts with a number
        match = re.match(r'^(\d+(?:\.\d+)*)\s+(.+)$', title)
        if match:
            section_num = match.group(1)
            section_title = match.group(2)
        else:
            # For sections without numbers (like Foreword, Introduction)
            section_num = f"0.{i}"
            section_title = title

        sections[section_num] = {
            'title': section_title,
            'level': level,
            'content': content,
            'page': page_num
        }

    doc.close()
    return sections


def parse_sections(text: str) -> dict:
    """Parse text into sections based on numbered headings (fallback method)."""
    sections = {}

    # Pattern for major section headings like "7 Profile format" or "7.2 Profile header"
    # Only match lines that look like actual section headers (not table entries, etc.)
    section_pattern = re.compile(
        r'^(\d+(?:\.\d+){0,3})\s+([A-Z][A-Za-z][^\n]{3,80})$',
        re.MULTILINE
    )

    matches = list(section_pattern.finditer(text))

    for i, match in enumerate(matches):
        section_num = match.group(1)
        section_title = match.group(2).strip()
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)

        content = clean_text(text[start:end])
        sections[section_num] = {
            'title': section_title,
            'content': content
        }

    return sections


def save_sections(sections: dict, output_dir: Path, spec_name: str):
    """Save sections to individual files."""
    spec_dir = output_dir / spec_name
    spec_dir.mkdir(parents=True, exist_ok=True)

    # Create index file
    index_lines = [f"# {spec_name} - Table of Contents\n\n"]

    for section_num in sorted(sections.keys(), key=lambda x: [int(p) for p in x.split('.')]):
        section = sections[section_num]
        safe_title = re.sub(r'[^\w\s-]', '', section['title'])[:50].strip()
        filename = f"{section_num.replace('.', '_')}_{safe_title.replace(' ', '_')}.md"

        # Write section file
        section_path = spec_dir / filename
        with open(section_path, 'w', encoding='utf-8') as f:
            f.write(f"# {section_num} {section['title']}\n\n")
            f.write(section['content'])

        index_lines.append(f"- [{section_num} {section['title']}]({filename})\n")

    # Write index
    with open(spec_dir / "INDEX.md", 'w', encoding='utf-8') as f:
        f.writelines(index_lines)


def main():
    base_dir = Path(__file__).parent
    pdfs_dir = base_dir / "pdfs"
    extracted_dir = base_dir / "extracted"
    organized_dir = base_dir / "organized"

    extracted_dir.mkdir(exist_ok=True)
    organized_dir.mkdir(exist_ok=True)

    for pdf_file in pdfs_dir.glob("*.pdf"):
        print(f"\nProcessing: {pdf_file.name}")
        spec_name = pdf_file.stem

        # Extract full text (with page markers for raw, clean for organized)
        print("  Extracting text...")
        text_raw = extract_pdf_text(pdf_file, include_page_markers=True)
        text_clean = extract_pdf_text_clean(pdf_file)

        # Save raw extracted text
        raw_path = extracted_dir / f"{spec_name}.txt"
        with open(raw_path, 'w', encoding='utf-8') as f:
            f.write(text_raw)
        print(f"  Saved raw text: {raw_path}")

        # Save clean text
        clean_path = extracted_dir / f"{spec_name}_clean.txt"
        with open(clean_path, 'w', encoding='utf-8') as f:
            f.write(text_clean)
        print(f"  Saved clean text: {clean_path}")

        # Extract and save TOC
        toc = extract_toc(pdf_file)
        if toc:
            toc_path = extracted_dir / f"{spec_name}_toc.txt"
            with open(toc_path, 'w', encoding='utf-8') as f:
                for level, title, page in toc:
                    indent = "  " * (level - 1)
                    f.write(f"{indent}{title} (p. {page})\n")
            print(f"  Saved TOC: {toc_path} ({len(toc)} entries)")

            # Parse sections using TOC
            print("  Parsing sections from TOC...")
            sections = parse_sections_from_toc(pdf_file, toc)
        else:
            # Fallback to regex-based parsing
            print("  No TOC found, parsing sections from text...")
            sections = parse_sections(text_clean)

        if sections:
            save_sections(sections, organized_dir, spec_name)
            print(f"  Organized {len(sections)} sections into: {organized_dir / spec_name}")
        else:
            print("  Warning: No sections found")


if __name__ == "__main__":
    main()
