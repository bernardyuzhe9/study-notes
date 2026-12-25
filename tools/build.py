#!/usr/bin/env python3
"""Rebuild the library indexes from every certs/<vendor>/<note>/meta.json.

Writes: catalog.json, README.md, TOPICS.md and index.html (the searchable home page).
Run it after adding or changing a note:  python tools/build.py
A GitHub Action also runs it on every push, so the indexes never go stale.
"""
import json, re, html, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "tools" / "config.json").read_text())
TOPICS = json.loads((ROOT / "tools" / "topics.json").read_text())
REPO = f"https://github.com/{CFG['repo']}/blob/{CFG['branch']}"
STATUS_COLOR = {"planned": "lightgrey", "studying": "orange", "booked": "blue", "passed": "brightgreen", "paused": "grey"}


def slug(text):
    """GitHub's heading anchor rule."""
    t = html.unescape(text).strip().lower()
    t = re.sub(r"[^\w\- ]", "", t)
    return t.replace(" ", "-")


def md_sections(md):
    """Split notes.md into {h2 heading: plain text}."""
    out, cur, buf = {}, None, []
    for line in md.splitlines():
        if line.startswith("## "):
            if cur:
                out[cur] = buf
            cur, buf = line[3:].strip(), []
        elif cur:
            buf.append(line)
    if cur:
        out[cur] = buf
    clean = {}
    for k, lines in out.items():
        t = " ".join(lines)
        t = re.sub(r"[#*`|>\[\]_]|\(http[^)]*\)", " ", t)
        clean[html.unescape(k)] = re.sub(r"\s+", " ", t).strip()[:6000]
    return clean


def load_notes():
    notes = []
    for meta_path in sorted(ROOT.glob("certs/*/*/meta.json")):
        folder = meta_path.parent
        m = json.loads(meta_path.read_text())
        rel = folder.relative_to(ROOT).as_posix()
        m["path"] = rel
        md_file = folder / "notes.md"
        texts = md_sections(md_file.read_text()) if md_file.exists() else {}
        for s in m.get("sections", []):
            heading = html.unescape(s.get("md", s["title"]))
            s["anchor"] = slug(heading)
            s["text"] = texts.get(heading, "")
            s["github"] = f"{REPO}/{rel}/notes.md#{s['anchor']}"
            s["local"] = f"{rel}/index.html#{s['id']}"
            s["online"] = (m.get("links", {}).get("visual", "") + "#" + s["id"]) if m.get("links", {}).get("visual") else ""
        m["key"] = f"{m['vendor']} {m['exam_code']}"
        m["open"] = rel + "/index.html"
        notes.append(m)
    order = {"studying": 0, "booked": 1, "planned": 2, "paused": 3, "passed": 4}
    notes.sort(key=lambda n: (order.get(n.get("status", ""), 9), n["vendor"], n["exam_code"]))
    return notes


def badge(label, value, color):
    v = value.replace("-", "--").replace(" ", "_")
    return f"![{label}: {value}](https://img.shields.io/badge/{label}-{v}-{color})"


def readme(notes, today):
    used = [t for t in TOPICS if any(t in s["topics"] for n in notes for s in n["sections"])]
    L = [f"# Study notes",
         "",
         f"Visual revision notes for cloud and AI certifications. **{len(notes)} notes · {len(used)} topics** · index rebuilt {today}.",
         "",
         *( [f"### [Open the notes website]({CFG['pages_url']})", "", "Search, filters, the topic map and every note's diagrams, in your browser.", ""] if CFG.get("pages_url") else [] ),
         *( [f"<sub>Private copy on Claude: [study notes library]({CFG['library_url']})</sub>", ""] if CFG.get("library_url") else [] ),
         "## Find anything in 10 seconds",
         "",
         "| You know… | Go to |",
         "| --- | --- |",
         "| the exam | [Certifications](#certifications) below |",
         "| the topic, not the exam | [Topic map](#topic-map): every cert's section on that topic, side by side |",
         "| a word, e.g. `SDRS` or `RAG` | Open the website and type it, or press `/` on GitHub to search this repo |",
         "",
         "## Certifications",
         "",
         "| Exam | Vendor | Status | Exam date | Open |",
         "| --- | --- | --- | --- | --- |"]
    for n in notes:
        site = CFG.get("pages_url", "")
        links = [f"[Visual]({site}{n['path']}/)" if site else f"[Visual page]({n['path']}/index.html)", f"[Text]({n['path']}/notes.md)"]
        if n.get("links", {}).get("visual"):
            links.append(f"[On Claude]({n['links']['visual']})")
        if n.get("links", {}).get("practice"):
            links.append(f"[Practice test]({n['links']['practice']})")
        st = n.get("status", "planned")
        L.append(f"| **{n['exam_code']}** {n['title']}<br><sub>{n['summary']}</sub> | {n['vendor']} | {badge('status', st, STATUS_COLOR.get(st, 'lightgrey'))} | {n.get('exam_date') or '—'} | {' · '.join(links)} |")
    L += ["", "**Visual** opens the note as a web page with its diagrams.", "",
          "## Topic map", "", "Each cell jumps to that topic inside a note's text version.", ""]
    L.append("| Topic | " + " | ".join(n["exam_code"] for n in notes) + " |")
    L.append("| --- |" + " --- |" * len(notes))
    for t in used:
        row = [f"[{TOPICS[t]}](TOPICS.md#{slug(TOPICS[t])})"]
        for n in notes:
            hits = [f"[{s['title']}]({n['path']}/notes.md#{s['anchor']})" for s in n["sections"] if t in s["topics"]]
            row.append("<br>".join(hits) or "·")
        L.append("| " + " | ".join(row) + " |")
    tags = sorted({t for n in notes for t in n.get("tags", [])})
    L += ["", "## Tags", "", " ".join(f"`{t}`" for t in tags), "",
          "## Add a new note", "",
          "1. `python tools/new_note.py --vendor AWS --code SAA-C03 --title \"AWS Solutions Architect Associate\"`",
          "2. Put the visual page in `index.html` and the text version in `notes.md` inside the new folder, then list its sections in `meta.json`.",
          "3. Push. The GitHub Action rebuilds this README, `TOPICS.md` and `index.html`.", "",
          "Details: [ADDING.md](ADDING.md)", "",
          "## Layout", "", "```",
          "certs/<vendor>/<exam-code>-<name>/",
          "  index.html   visual notes (open in a browser)",
          "  notes.md     text version (searchable on GitHub)",
          "  meta.json    status, tags, sections and their topics",
          "tools/         build.py, new_note.py, topics.json, config.json",
          "index.html     searchable home page for all notes",
          "TOPICS.md      every topic across every cert", "```", ""]
    return "\n".join(L)


def topics_md(notes):
    L = ["# Topics across all certifications", "", "Same topic, different exams: compare how each vendor frames it.", ""]
    for t, name in TOPICS.items():
        rows = [(n, s) for n in notes for s in n["sections"] if t in s["topics"]]
        if not rows:
            continue
        L += [f"## {name}", ""]
        for n, s in rows:
            online = f" · [visual]({s['online']})" if s["online"] else ""
            L.append(f"- **{n['vendor']} {n['exam_code']}** · [{s['title']}]({n['path']}/notes.md#{s['anchor']}){online}")
        L.append("")
    return "\n".join(L)


def home(notes, today, online=False):
    if online:  # hosted copy: every "Open visual" link goes to the Claude page instead of a local file
        notes = json.loads(json.dumps(notes))
        for n in notes:
            n["open"] = n.get("links", {}).get("visual") or f"{REPO}/{n['path']}/notes.md"
            for s in n["sections"]:
                s["local"] = s["online"] or s["github"]
    data = json.dumps({"notes": notes, "topics": TOPICS, "today": today}, ensure_ascii=False).replace("</", "<\\/")
    tpl = (ROOT / "tools" / "home_template.html").read_text()
    return tpl.replace("/*DATA*/null", data)


def main():
    today = datetime.date.today().isoformat()
    notes = load_notes()
    (ROOT / "catalog.json").write_text(json.dumps(notes, ensure_ascii=False, indent=1))
    (ROOT / "README.md").write_text(readme(notes, today))
    (ROOT / "TOPICS.md").write_text(topics_md(notes))
    (ROOT / "index.html").write_text(home(notes, today))
    (ROOT / "dist").mkdir(exist_ok=True)
    (ROOT / "dist" / "library-online.html").write_text(home(notes, today, online=True))
    print(f"Indexed {len(notes)} notes, {sum(len(n['sections']) for n in notes)} sections.")


if __name__ == "__main__":
    main()
