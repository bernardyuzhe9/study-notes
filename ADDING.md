# Adding a note

## The quick way
Ask Claude: *"Add my notes for <exam> to study-notes."* It creates the folder, the visual page, the text version and `meta.json`, then pushes.

## By hand
1. `python tools/new_note.py --vendor Azure --code AZ-305 --title "Azure Solutions Architect Expert"`
2. In the new folder:
   - `index.html`: the visual notes. Give each main `<section>` an `id`.
   - `notes.md`: a text version with one `## heading` per section, so GitHub search finds words inside it.
   - `meta.json`: fill in status, summary, tags, links, and one entry per section:
     - `id`: the section's id in `index.html`
     - `md`: the exact `##` heading in `notes.md`
     - `topics`: one or more keys from `tools/topics.json`
3. `python tools/build.py`, or just push and let the Action do it.

## Rules that keep it findable
- **Folder name:** `certs/<vendor>/<exam-code>-<name>`, all lower case.
- **Status:** `planned`, `studying`, `booked`, `passed` or `paused`. Update it when it changes, and add `exam_date` once booked.
- **Topics:** reuse keys from `tools/topics.json`. Add a new key there only when no existing topic fits, so the topic map stays comparable across certifications.
- **Tags:** short, lower case, hyphenated, e.g. `disaster-recovery`.
- **Sources:** name the course or guide, but never commit the original PDFs or slides. They are copyrighted.
