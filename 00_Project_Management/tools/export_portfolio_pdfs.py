"""Export the portfolio Markdown documents to PDF (Portfolio/pdf/).

Usage:
    python export_portfolio_pdfs.py "<repository root>" "<path to msedge.exe>"

Requires two third-party packages (unlike the generator scripts, which use only
the standard library): `markdown` and `pymdown-extensions`.
    pip install markdown pymdown-extensions

How it works:
- Each Markdown file is converted to a standalone HTML page with print CSS.
- Relative links (to other repository files) are turned into plain text,
  because they would not work inside a PDF. External http(s) links are kept.
- Microsoft Edge (headless) prints each page to PDF without the browser's own
  header/footer (which would print the local file path); page numbers come from
  CSS @page margin boxes instead.
- The Markdown files remain the editable originals.
"""
import html
import pathlib
import re
import subprocess
import sys
import tempfile

import markdown

DOCS = [
    "FF-PORT-001_Case_Study.md",
    "FF-PORT-002_Resume_and_LinkedIn.md",
    "FF-PORT-003_Interview_Presentation.md",
    "FF-PORT-004_Interview_Question_Bank.md",
    "FF-PORT-005_Walkthrough_Script.md",
    "FF-PORT-006_Skill_Gap_Assessment.md",
    "FF-MENTOR-REVIEW-001_External_Review_Request.md",
]

CSS = """
@page { size: A4; margin: 18mm 16mm 20mm 16mm;
  @bottom-left { content: "FoodFlow 360 – simulated engagement; AI-assisted documents"; font: 8pt Calibri, Arial, sans-serif; color: #6b7477; }
  @bottom-right { content: "Page " counter(page) " of " counter(pages); font: 8pt Calibri, Arial, sans-serif; color: #6b7477; } }
body { font: 10.5pt/1.45 Calibri, Arial, sans-serif; color: #1F2A2E; }
h1 { font-family: Cambria, Georgia, serif; font-size: 20pt; color: #1F2A2E; border-bottom: 3px solid #D9532B; padding-bottom: 4px; }
h2 { font-family: Cambria, Georgia, serif; font-size: 14.5pt; color: #2E7D6B; margin-top: 18px; break-after: avoid; }
h3, h4 { font-family: Cambria, Georgia, serif; font-size: 12pt; break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 8px 0; font-size: 9pt; }
th, td { border: 1px solid #c9d0d2; padding: 4px 6px; vertical-align: top; text-align: left; }
th { background: #F1F3F4; }
tr { break-inside: avoid; }
blockquote { border-left: 4px solid #D9532B; margin: 8px 0; padding: 4px 10px; background: #fbf3ef; }
code { font: 9pt Consolas, monospace; background: #F1F3F4; padding: 0 2px; }
pre { background: #F1F3F4; padding: 8px; white-space: pre-wrap; font-size: 8.5pt; }
a { color: #1F5F8B; text-decoration: none; }
.reflink { color: #1F2A2E; }
"""

LINK_RE = re.compile(r'<a href="([^"]+)">(.*?)</a>', re.S)


def neutralise_links(body: str) -> str:
    def repl(m):
        href, text = m.group(1), m.group(2)
        if href.startswith(("http://", "https://", "mailto:")):
            return m.group(0)
        return f'<span class="reflink">{text}</span>'
    return LINK_RE.sub(repl, body)


def main():
    root = pathlib.Path(sys.argv[1])
    edge = sys.argv[2]
    src_dir = root / "Portfolio"
    out_dir = src_dir / "pdf"
    out_dir.mkdir(exist_ok=True)
    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "pymdownx.tasklist"])
    failures = 0
    with tempfile.TemporaryDirectory() as tmp:
        for name in DOCS:
            text = (src_dir / name).read_text(encoding="utf-8")
            md.reset()
            body = neutralise_links(md.convert(text))
            title = html.escape(text.splitlines()[0].lstrip("# ").strip())
            page = (f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>{title}</title>"
                    f"<style>{CSS}</style></head><body>{body}</body></html>")
            html_path = pathlib.Path(tmp) / (pathlib.Path(name).stem + ".html")
            html_path.write_text(page, encoding="utf-8")
            pdf_path = out_dir / (pathlib.Path(name).stem + ".pdf")
            if pdf_path.exists():
                pdf_path.unlink()
            subprocess.run([edge, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                            f"--print-to-pdf={pdf_path}", html_path.as_uri()],
                           check=False, timeout=120, capture_output=True)
            ok = pdf_path.exists() and pdf_path.stat().st_size > 5000
            failures += not ok
            print(f"{'OK  ' if ok else 'FAIL'} {pdf_path.name} ({pdf_path.stat().st_size if pdf_path.exists() else 0} bytes)")
    print(f"{len(DOCS) - failures} of {len(DOCS)} PDFs written")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
