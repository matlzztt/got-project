"""Render canon Markdown to PDF handouts via Edge headless print-to-pdf.

    python build_handouts.py characters/sturm/canon [out_dir]

Needs `markdown` (installed in pdf/.venv). Must be run from PowerShell or
cmd -- Edge exits silently without writing a file under the Bash sandbox.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import markdown

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

CSS = """
@page { size: A4; margin: 18mm 16mm; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body {
  font-family: "Georgia", "Cambria", serif;
  font-size: 10.5pt; line-height: 1.5; color: #1a1a1a;
  max-width: none; margin: 0;
}
h1 {
  font-size: 20pt; letter-spacing: .02em; margin: 0 0 .2em;
  border-bottom: 2px solid #1a1a1a; padding-bottom: .25em;
}
h2 {
  font-size: 14pt; margin: 1.6em 0 .5em; border-bottom: 1px solid #bbb;
  padding-bottom: .15em; break-after: avoid;
}
h3 { font-size: 11.5pt; margin: 1.2em 0 .35em; break-after: avoid; }
h4, h5, h6 { font-size: 10.5pt; margin: 1em 0 .3em; break-after: avoid; }
p { margin: 0 0 .6em; }
ul, ol { margin: 0 0 .7em; padding-left: 1.4em; }
li { margin-bottom: .2em; }
hr { border: none; border-top: 1px solid #ccc; margin: 1.4em 0; }
blockquote {
  margin: .8em 0; padding: .1em 0 .1em 1em;
  border-left: 3px solid #999; color: #444; font-style: italic;
}
code, pre { font-family: "Consolas", monospace; font-size: 9pt; }
code { background: #f2f2f2; padding: .1em .3em; border-radius: 2px; }
pre { background: #f6f6f6; padding: .7em; border-radius: 3px; overflow-wrap: break-word;
      white-space: pre-wrap; break-inside: avoid; }
pre code { background: none; padding: 0; }
table {
  border-collapse: collapse; width: 100%; margin: .8em 0;
  font-size: 9pt; table-layout: auto;
}
th, td {
  border: 1px solid #bbb; padding: .35em .5em;
  text-align: left; vertical-align: top; overflow-wrap: anywhere;
}
th { background: #ececec; font-weight: bold; }
tr { break-inside: avoid; }
a { color: #1a1a1a; text-decoration: none; border-bottom: 1px dotted #888; }
strong { font-weight: 700; }
"""

HTML = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>{title}</title><style>{css}</style></head>
<body>{body}</body></html>
"""


def convert(md_path: Path, out_path: Path) -> None:
    text = md_path.read_text(encoding="utf-8")
    body = markdown.markdown(
        text,
        extensions=["tables", "attr_list", "sane_lists", "footnotes",
                    "fenced_code", "toc", "md_in_html"],
        output_format="html5",
    )
    html = HTML.format(title=md_path.stem, css=CSS, body=body)

    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False,
                                     encoding="utf-8") as fh:
        fh.write(html)
        tmp = Path(fh.name)

    try:
        subprocess.run(
            [EDGE, "--headless=new", "--disable-gpu", "--no-sandbox",
             "--no-pdf-header-footer", "--run-all-compositor-stages-before-draw",
             "--virtual-time-budget=4000",
             f"--print-to-pdf={out_path}", tmp.as_uri()],
            check=True, capture_output=True, timeout=180,
        )
    finally:
        tmp.unlink(missing_ok=True)

    if not out_path.exists():
        raise RuntimeError(f"Edge produced no output for {md_path.name}")


def main() -> int:
    src = Path(sys.argv[1])
    out_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else src
    out_dir.mkdir(parents=True, exist_ok=True)

    files = sorted(src.glob("*.md"))
    if not files:
        print(f"no .md files in {src}")
        return 1

    for md in files:
        pdf = out_dir / f"{md.stem}.pdf"
        convert(md, pdf)
        print(f"{md.name:28} -> {pdf.name:28} {pdf.stat().st_size / 1024:8.1f} KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
