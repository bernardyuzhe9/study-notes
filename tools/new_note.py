#!/usr/bin/env python3
"""Create a folder for a new note.

Example:
  python tools/new_note.py --vendor AWS --code SAA-C03 --title "AWS Solutions Architect Associate"
"""
import argparse, json, re, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

p = argparse.ArgumentParser()
p.add_argument("--vendor", required=True, help="AWS, Huawei, Azure, Google, Anthropic, TOGAF, CompTIA ...")
p.add_argument("--code", required=True, help="Exam code, e.g. SAA-C03")
p.add_argument("--title", required=True)
p.add_argument("--level", default="")
a = p.parse_args()

name = re.sub(r"[^a-z0-9]+", "-", f"{a.code} {a.title}".lower()).strip("-")
folder = ROOT / "certs" / a.vendor.lower() / name
folder.mkdir(parents=True, exist_ok=False)
meta = {
    "title": a.title, "short": a.title, "vendor": a.vendor, "exam_code": a.code.upper(),
    "level": a.level, "status": "planned", "exam_date": None,
    "updated": datetime.date.today().isoformat(),
    "summary": "One sentence on what this exam tests.",
    "tags": [], "links": {}, "sources": [],
    "sections": [{"id": "section-id-in-index-html", "title": "Short name", "md": "Exact ## heading in notes.md", "topics": ["fundamentals"]}],
}
(folder / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False))
(folder / "notes.md").write_text(f"# {a.title} ({a.code.upper()}) notes\n\n## First section\n\n- …\n")
(folder / "index.html").write_text("<!DOCTYPE html><title>" + a.title + "</title><link rel=\"icon\" href=\"../../../icon.svg\" type=\"image/svg+xml\"><link rel=\"apple-touch-icon\" href=\"../../../apple-touch-icon.png\"><body><a id=\"home-link\" href=\"../../../\">← All study notes</a><p>Visual notes go here.</p>")
print(f"Created {folder.relative_to(ROOT)}. Topics to choose from: tools/topics.json")
