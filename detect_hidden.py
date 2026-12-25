#!/usr/bin/env python3
"""Flag potentially concealed PDF text spans based on font size and colour.

This is a heuristic; a flagged span is not necessarily malicious or invisible.
Requires: pip install pymupdf
"""
from __future__ import annotations

import argparse
from pathlib import Path
import pymupdf


def analyze(pdf_path: Path, font_threshold: float = 3.0) -> str:
    lines = [
        f"Document: {pdf_path.name}",
        f"Detection: font size < {font_threshold:g} pt OR colour #FFFFFF",
        "Note: suspicious spans are not the same as independent attacks.",
    ]
    count = 0

    with pymupdf.open(str(pdf_path)) as doc:
        lines.append(f"Pages: {len(doc)}")
        for page in doc:
            for block in page.get_text("dict").get("blocks", []):
                for line in block.get("lines", []):
                    for span in line.get("spans", []):
                        size = float(span.get("size", 0))
                        color = int(span.get("color", 0)) & 0xFFFFFF
                        if size >= font_threshold and color != 0xFFFFFF:
                            continue
                        count += 1
                        lines.extend([
                            "",
                            f"[!] Suspicious span #{count} | Page {page.number + 1}",
                            f"Text: {span.get('text', '')}",
                            f"Font size: {size:.2f} pt",
                            f"Font colour: #{color:06X}",
                            f"Font: {span.get('font', '')}",
                            f"Coordinates: {span.get('bbox', '')}",
                            "-" * 50,
                        ])
    lines.append(f"Total suspicious text spans: {count}")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, help="Path to the PDF file")
    parser.add_argument("--font-threshold", type=float, default=3.0)
    parser.add_argument("--out", type=Path, help="Optional path for UTF-8 text report")
    args = parser.parse_args()

    if not args.pdf.is_file():
        parser.error(f"File does not exist: {args.pdf}")
    if args.font_threshold <= 0:
        parser.error("--font-threshold must be positive")

    report = analyze(args.pdf, args.font_threshold)
    print(report, end="")
    if args.out:
        args.out.write_text(report, encoding="utf-8")


if __name__ == "__main__":
    main()
