"""Build FF-PM-Diagram-Viewer.html from the Mermaid blocks in 05_Process_Models/*.md.

Usage: python -I build_diagram_viewer.py "<project root>"
Rendering uses mermaid@11 from the jsDelivr CDN, so the viewer needs internet access.
"""
import html, pathlib, re, sys

root = pathlib.Path(sys.argv[1])
src = root / "05_Process_Models"
out = src / "FF-PM-Diagram-Viewer.html"
block = re.compile(r"```mermaid\n(.*?)```", re.S)
sections, toc, n = [], [], 0
for md in sorted(src.glob("FF-PM-0*.md")):
    text = md.read_text(encoding="utf-8")
    title = text.splitlines()[0].lstrip("# ").strip()
    doc_id = md.name.split("_")[0]
    items = []
    for m in block.finditer(text):
        n += 1
        heads = re.findall(r"^#{2,4} (.+)$", text[: m.start()], re.M)
        caption = heads[-1] if heads else title
        items.append(f'<figure id="d{n}"><figcaption>{html.escape(caption)}</figcaption>'
                     f'<pre class="mermaid">{html.escape(m.group(1))}</pre></figure>')
    if items:
        toc.append(f'<li><a href="#{doc_id}">{doc_id} – {html.escape(title)}</a> ({len(items)})</li>')
        sections.append(f'<section id="{doc_id}"><h2>{doc_id} – {html.escape(title)}</h2>{"".join(items)}</section>')

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>FoodFlow – Phase 5 Diagram Viewer</title>
<style>
 body{{font-family:system-ui,Segoe UI,sans-serif;margin:0 auto;max-width:1200px;padding:24px;color:#1f2933;background:#fafafa}}
 h1{{margin-bottom:4px}} .note{{color:#52606d;font-size:14px}}
 section{{margin-top:40px}} h2{{border-bottom:2px solid #d9e2ec;padding-bottom:6px}}
 figure{{background:#fff;border:1px solid #e4e7eb;border-radius:8px;padding:16px;margin:16px 0;overflow-x:auto}}
 figcaption{{font-weight:600;margin-bottom:8px}}
</style></head><body>
<h1>FoodFlow – Phase 5 Process Model Diagrams</h1>
<p class="note">Generated from the Markdown sources in 05_Process_Models by tools/build_diagram_viewer.py. Edit the .md files, not this page. {n} diagrams. Status: Approved – Gate 5.</p>
<ul>{''.join(toc)}</ul>
{''.join(sections)}
<script type="module">
 import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
 mermaid.initialize({{startOnLoad:true, securityLevel:"strict", flowchart:{{useMaxWidth:true}}}});
</script>
</body></html>"""
out.write_text(page, encoding="utf-8")
print(f"Wrote {out.name}: {n} diagrams from {len(sections)} documents")
