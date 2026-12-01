#!/usr/bin/env python3
"""
Convert Markdown files to beautifully formatted DOCX documents.

This script converts Markdown (.md) files to Word documents (.docx) with
professional formatting including proper heading styles, code blocks, tables,
lists, and more.

Usage:
    python convert_md_to_docx.py input.md [output.docx]
    python convert_md_to_docx.py --directory docs/threat_modeling
"""

import argparse
import os
import re
import sys
import traceback
from pathlib import Path
from typing import List, Tuple

try:
    from docx import Document
    from docx.shared import Pt, RGBColor, Inches
    from docx.enum.style import WD_STYLE_TYPE
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
except ImportError:
    print("Error: Required package 'python-docx' is not installed.")
    print("Install it with: pip install python-docx")
    sys.exit(1)

try:
    import markdown
    from markdown.extensions import tables, fenced_code, codehilite
except ImportError:
    print("Error: Required package 'markdown' is not installed.")
    print("Install it with: pip install markdown")
    sys.exit(1)


class MarkdownToDocxConverter:
    """Convert Markdown to DOCX with beautiful formatting."""

    def __init__(self):
        self.doc = Document()
        self._setup_styles()

    def _setup_styles(self):
        """Set up custom styles for the document."""
        styles = self.doc.styles

        # Configure Normal style
        normal_style = styles["Normal"]
        normal_font = normal_style.font
        normal_font.name = "Calibri"
        normal_font.size = Pt(11)
        normal_font.color.rgb = RGBColor(0, 0, 0)

        # Configure heading styles
        heading_configs = {
            "Heading 1": {"size": 18, "bold": True, "color": RGBColor(31, 78, 121)},
            "Heading 2": {"size": 16, "bold": True, "color": RGBColor(47, 117, 181)},
            "Heading 3": {"size": 14, "bold": True, "color": RGBColor(68, 114, 196)},
            "Heading 4": {"size": 12, "bold": True, "color": RGBColor(68, 114, 196)},
            "Heading 5": {"size": 11, "bold": True, "color": RGBColor(68, 114, 196)},
            "Heading 6": {"size": 11, "bold": True, "color": RGBColor(89, 89, 89)},
        }

        for style_name, config in heading_configs.items():
            try:
                style = styles[style_name]
                font = style.font
                font.name = "Calibri"
                font.size = Pt(config["size"])
                font.bold = config["bold"]
                font.color.rgb = config["color"]
                style.paragraph_format.space_before = Pt(12)
                style.paragraph_format.space_after = Pt(6)
            except KeyError:
                pass

        # Create or configure Code style
        try:
            code_style = styles["Code"]
        except KeyError:
            code_style = styles.add_style("Code", WD_STYLE_TYPE.PARAGRAPH)

        code_font = code_style.font
        code_font.name = "Consolas"
        code_font.size = Pt(9)
        code_font.color.rgb = RGBColor(51, 51, 51)
        code_style.paragraph_format.left_indent = Inches(0.5)
        code_style.paragraph_format.space_before = Pt(6)
        code_style.paragraph_format.space_after = Pt(6)

        # Add shading to code blocks
        try:
            pPr = code_style.element.get_or_add_pPr()
            shd = OxmlElement("w:shd")
            shd.set(qn("w:fill"), "F5F5F5")
            pPr.append(shd)
        except:
            pass

        # Create Quote style
        try:
            quote_style = styles["Quote"]
        except KeyError:
            quote_style = styles.add_style("Quote", WD_STYLE_TYPE.PARAGRAPH)

        quote_font = quote_style.font
        quote_font.name = "Calibri"
        quote_font.size = Pt(11)
        quote_font.italic = True
        quote_font.color.rgb = RGBColor(89, 89, 89)
        quote_style.paragraph_format.left_indent = Inches(0.5)
        quote_style.paragraph_format.space_before = Pt(6)
        quote_style.paragraph_format.space_after = Pt(6)

    def _is_table_row(self, line: str) -> bool:
        """Check if a line is a table row."""
        line = line.strip()
        return line.startswith("|") and line.endswith("|") and line.count("|") >= 2

    def _is_table_separator(self, line: str) -> bool:
        """Check if a line is a table separator (e.g., | --- | --- |)."""
        line = line.strip()
        if not (line.startswith("|") and line.endswith("|")):
            return False
        # Remove pipes and check if it's all dashes, colons, and spaces
        content = line.strip("|")
        parts = [part.strip() for part in content.split("|")]
        return all(re.match(r"^:?-+:?$", part) for part in parts if part)

    def _parse_table_row(self, line: str) -> List[str]:
        """Parse a table row into cells."""
        line = line.strip()
        if line.startswith("|"):
            line = line[1:]
        if line.endswith("|"):
            line = line[:-1]
        return [cell.strip() for cell in line.split("|")]

    def _add_table(self, rows: List[List[str]], small_font: bool = False):
        """Add a beautifully formatted table to the document."""
        if not rows or len(rows) < 1:
            return

        # Find the maximum number of columns
        max_cols = max(len(row) for row in rows)

        # Normalize rows to have the same number of columns
        normalized_rows = []
        for row in rows:
            if len(row) < max_cols:
                # Pad with empty strings
                row = row + [""] * (max_cols - len(row))
            normalized_rows.append(row[:max_cols])  # Trim if too long

        # Create table with header and body rows
        table = self.doc.add_table(rows=len(normalized_rows), cols=max_cols)
        table.style = "Light Grid Accent 1"
        table.alignment = WD_TABLE_ALIGNMENT.CENTER

        # Apply formatting to all cells
        for i, row_data in enumerate(normalized_rows):
            row = table.rows[i]
            for j, cell_text in enumerate(row_data):
                cell = row.cells[j]

                # Set cell text with formatting
                cell.text = ""
                paragraph = cell.paragraphs[0]
                self._add_formatted_text(paragraph, cell_text)

                # Header row formatting (first row)
                if i == 0:
                    # Bold text and background color for header
                    for run in paragraph.runs:
                        run.font.bold = True
                        run.font.color.rgb = RGBColor(255, 255, 255)

                    # Set background color
                    shading_elm = OxmlElement("w:shd")
                    shading_elm.set(qn("w:fill"), "4472C4")  # Blue background
                    cell._element.get_or_add_tcPr().append(shading_elm)

                    # Center align header text
                    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                else:
                    # Alternate row colors for better readability
                    if i % 2 == 0:
                        shading_elm = OxmlElement("w:shd")
                        shading_elm.set(qn("w:fill"), "F2F2F2")  # Light gray
                        cell._element.get_or_add_tcPr().append(shading_elm)

                # Cell padding and alignment
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                paragraph.paragraph_format.space_before = Pt(4)
                paragraph.paragraph_format.space_after = Pt(4)

                # Set font size for all cell content
                for run in paragraph.runs:
                    run.font.size = Pt(9 if small_font else 10)

    def _parse_markdown_line(self, line: str) -> Tuple[str, str, int]:
        """Parse a markdown line and return its type, content, and level."""
        line = line.rstrip()

        # Check for headers
        if line.startswith("#"):
            match = re.match(r"^(#{1,6})\s+(.+)$", line)
            if match:
                level = len(match.group(1))
                content = match.group(2)
                return "heading", content, level

        # Check for tables
        if self._is_table_row(line):
            if self._is_table_separator(line):
                return "table_separator", line, 0
            return "table_row", line, 0

        # Check for code blocks
        if line.startswith("```"):
            return "code_fence", line[3:].strip(), 0

        # Check for blockquotes
        if line.startswith(">"):
            content = line[1:].strip()
            return "quote", content, 0

        # Check for horizontal rules
        if re.match(r"^[\-\*\_]{3,}$", line.strip()):
            return "hr", "", 0

        # Check for unordered list items
        if re.match(r"^[\*\-\+]\s+", line):
            content = re.sub(r"^[\*\-\+]\s+", "", line)
            indent = len(line) - len(line.lstrip())
            return "ul", content, indent // 2

        # Check for ordered list items
        if re.match(r"^\d+\.\s+", line):
            content = re.sub(r"^\d+\.\s+", "", line)
            indent = len(line) - len(line.lstrip())
            return "ol", content, indent // 2

        # Regular paragraph
        return "paragraph", line, 0

    def _add_formatted_text(self, paragraph, text: str):
        """Add formatted text with inline markdown (bold, italic, code, links)."""
        # Normalize HTML entities
        text = text.replace("&nbsp;", " ").replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
        # Pattern to match inline markdown elements
        pattern = r"(\*\*\*(.+?)\*\*\*|\*\*(.+?)\*\*|\*(.+?)\*|_(.+?)_|`(.+?)`|\[(.+?)\]\((.+?)\))"

        last_end = 0
        for match in re.finditer(pattern, text):
            # Add text before the match
            if match.start() > last_end:
                paragraph.add_run(text[last_end : match.start()])

            # Add formatted text
            if match.group(2):  # ***bold italic***
                run = paragraph.add_run(match.group(2))
                run.bold = True
                run.italic = True
            elif match.group(3):  # **bold**
                run = paragraph.add_run(match.group(3))
                run.bold = True
            elif match.group(4) or match.group(5):  # *italic* or _italic_
                content = match.group(4) or match.group(5)
                run = paragraph.add_run(content)
                run.italic = True
            elif match.group(6):  # `code`
                run = paragraph.add_run(match.group(6))
                run.font.name = "Consolas"
                run.font.size = Pt(10)
                run.font.color.rgb = RGBColor(199, 37, 78)
            elif match.group(7) and match.group(8):  # [text](url)
                run = paragraph.add_run(match.group(7))
                run.font.color.rgb = RGBColor(5, 99, 193)
                run.font.underline = True

            last_end = match.end()

        # Add remaining text
        if last_end < len(text):
            paragraph.add_run(text[last_end:])

    def convert_file(self, input_path: str, output_path: str = None):
        """Convert a single Markdown file to DOCX."""
        input_path = Path(input_path)

        if not input_path.exists():
            raise FileNotFoundError(f"Input file not found: {input_path}")

        if not output_path:
            output_path = input_path.with_suffix(".docx")
        else:
            output_path = Path(output_path)

        print(f"Converting: {input_path} -> {output_path}")

        # Read the markdown file
        with open(input_path, "r", encoding="utf-8") as f:
            lines = f.readlines()

        # Parse and convert
        in_code_block = False
        code_lines = []
        in_table = False
        table_rows = []
        in_center = False
        in_small_font = False
        first_heading2 = True

        for line_num, line in enumerate(lines, 1):
            stripped = line.strip()

            # Handle HTML <div> tags — skip them but track context
            if stripped.startswith("<div"):
                if 'align="center"' in stripped:
                    in_center = True
                if "font-size" in stripped:
                    in_small_font = True
                continue
            if stripped == "</div>":
                in_center = False
                in_small_font = False
                continue

            # Normalize line for parsing
            line = line.replace("&nbsp;", " ")

            try:
                line_type, content, level = self._parse_markdown_line(line)
            except Exception as e:
                print(f"Error parsing line {line_num}: {line[:50]}...")
                print(f"Error details: {e}")
                raise

            # Handle code blocks
            if line_type == "code_fence":
                # Finish any pending table
                if in_table:
                    self._add_table(table_rows, small_font=in_small_font)
                    table_rows = []
                    in_table = False

                if in_code_block:
                    # End of code block
                    code_text = "\n".join(code_lines)
                    p = self.doc.add_paragraph(code_text, style="Code")
                    if in_center:
                        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    code_lines = []
                    in_code_block = False
                else:
                    # Start of code block
                    in_code_block = True
                continue

            if in_code_block:
                code_lines.append(line.rstrip())
                continue

            # Handle table rows
            if line_type == "table_row":
                if not in_table:
                    in_table = True
                table_rows.append(self._parse_table_row(content))
                continue
            elif line_type == "table_separator":
                # Skip separator line (it's just for markdown formatting)
                continue
            else:
                # If we were in a table and hit a non-table line, finish the table
                if in_table:
                    self._add_table(table_rows, small_font=in_small_font)
                    table_rows = []
                    in_table = False

            # Handle different line types
            if line_type == "heading":
                p = self.doc.add_heading(content, level=level)
                # Use page_break_before on the heading itself to avoid blank pages
                if level == 2:
                    if not first_heading2:
                        p.paragraph_format.page_break_before = True
                    first_heading2 = False
                if in_center:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            elif line_type == "quote":
                p = self.doc.add_paragraph(style="Quote")
                self._add_formatted_text(p, content)
            elif line_type == "hr":
                pass  # Skip horizontal rules (---) — they become page breaks via h2 logic
            elif line_type == "ul":
                p = self.doc.add_paragraph(style="List Bullet")
                self._add_formatted_text(p, content)
                if level > 0:
                    p.paragraph_format.left_indent = Inches(0.5 * level)
            elif line_type == "ol":
                p = self.doc.add_paragraph(style="List Number")
                self._add_formatted_text(p, content)
                if level > 0:
                    p.paragraph_format.left_indent = Inches(0.5 * level)
            elif line_type == "paragraph":
                if content.strip():  # Only add non-empty paragraphs
                    p = self.doc.add_paragraph()
                    self._add_formatted_text(p, content)
                    if in_center:
                        p.alignment = WD_ALIGN_PARAGRAPH.CENTER

        # Finish any pending table at end of file
        if in_table:
            self._add_table(table_rows, small_font=in_small_font)

        # Save the document
        self.doc.save(output_path)
        print(f"✓ Successfully created: {output_path}")

    def convert_directory(self, directory: str, recursive: bool = False):
        """Convert all Markdown files in a directory."""
        directory = Path(directory)

        if not directory.exists() or not directory.is_dir():
            raise NotADirectoryError(f"Directory not found: {directory}")

        pattern = "**/*.md" if recursive else "*.md"
        md_files = list(directory.glob(pattern))

        if not md_files:
            print(f"No Markdown files found in: {directory}")
            return

        print(f"Found {len(md_files)} Markdown file(s)")

        for md_file in md_files:
            try:
                converter = MarkdownToDocxConverter()
                converter.convert_file(md_file)
            except Exception as e:
                print(f"✗ Error converting {md_file}: {e}")


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Convert Markdown files to beautifully formatted DOCX documents.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s input.md
  %(prog)s input.md output.docx
  %(prog)s --directory docs/threat_modeling
  %(prog)s --directory docs --recursive
        """,
    )

    parser.add_argument(
        "input",
        nargs="?",
        help="Input Markdown file or directory (with --directory flag)",
    )

    parser.add_argument(
        "output",
        nargs="?",
        help="Output DOCX file (optional, defaults to input name with .docx extension)",
    )

    parser.add_argument(
        "-d",
        "--directory",
        metavar="DIR",
        help="Convert all Markdown files in the specified directory",
    )

    parser.add_argument(
        "-r",
        "--recursive",
        action="store_true",
        help="Recursively process subdirectories (use with --directory)",
    )

    args = parser.parse_args()

    try:
        if args.directory:
            converter = MarkdownToDocxConverter()
            converter.convert_directory(args.directory, args.recursive)
        elif args.input:
            converter = MarkdownToDocxConverter()
            converter.convert_file(args.input, args.output)
        else:
            parser.print_help()
            return 1

        return 0

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())
