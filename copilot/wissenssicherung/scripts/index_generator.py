#!/usr/bin/env python3
"""index_generator.py — Erneuert die Übersichten eines Wissensordners (OKF-Bundle).

1. Für jede `index.md` mit den Markern `<!-- okf:index:start -->` … `<!-- okf:index:end -->`
   wird die Tabelle der Themendateien im selben Ordner aus deren Frontmatter
   (title, description, type, status) neu erzeugt.
2. Im Stamm-`index.md` wird zwischen `<!-- ws:offen:start -->` … `<!-- ws:offen:end -->`
   die Liste aller `[NACHFRAGEN: …]`-Markierungen aus den Themendateien eingesetzt,
   jeweils mit Link zur Fundstelle.

Standard ist ein Probelauf (zeigt, was sich ändern würde). Mit --write wird gespeichert.
Deterministisch, nur Standardbibliothek.

Verwendung:
    python index_generator.py                          # Demo mit eingebautem Beispiel
    python index_generator.py ./muster-wissen          # Probelauf
    python index_generator.py ./muster-wissen --write
    python index_generator.py ./muster-wissen --output json
    python index_generator.py ./arbeitskopie --write --ohne-rueckfragen   # Teilkopie (SharePoint-Modus)
"""

import argparse
import json
import os
import re
import sys
import tempfile

START = "<!-- okf:index:start -->"
END = "<!-- okf:index:end -->"
OFFEN_START = "<!-- ws:offen:start -->"
OFFEN_END = "<!-- ws:offen:end -->"
RESERVED = {"index.md", "log.md"}
NACHFRAGEN_RE = re.compile(r"\[NACHFRAGEN:\s*([^\]]+)\]")
CODE_RE = re.compile(r"```.*?```|`[^`\n]*`", re.S)


def parse_frontmatter(text):
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    fm = {}
    for line in text[3:end].strip("\n").splitlines():
        if line and not line.startswith((" ", "\t", "#")) and ":" in line:
            key, _, val = line.partition(":")
            val = val.split(" #", 1)[0]
            fm[key.strip()] = val.strip().strip('"').strip("'")
    return fm


def cell(s):
    return s.replace("|", "/").replace("\n", " ").strip()


def concept_files(folder):
    for name in sorted(os.listdir(folder)):
        full = os.path.join(folder, name)
        if name.endswith(".md") and name not in RESERVED and os.path.isfile(full):
            yield name, full


def concept_rows(folder):
    rows = []
    # Unterordner mit eigener index.md als Zeile aufnehmen (z. B. wettbewerber/)
    for name in sorted(os.listdir(folder)):
        sub = os.path.join(folder, name)
        if os.path.isdir(sub) and not name.startswith(".") and os.path.exists(os.path.join(sub, "index.md")):
            rows.append(f"| [{name}/]({name}/index.md) | Unterordner | – | – |")
    for name, full in concept_files(folder):
        try:
            with open(full, "r", encoding="utf-8") as f:
                fm = parse_frontmatter(f.read())
        except (IOError, OSError, UnicodeDecodeError):
            fm = {}
        slug = name[:-3]
        title = cell(fm.get("title", slug))
        what = cell(fm.get("description", title))
        rows.append(f"| [{title}]({name}) | {what} | {cell(fm.get('type', '?'))} | {cell(fm.get('status', ''))} |")
    if not rows:
        return ["_(noch keine Themen)_"]
    return ["| Thema | Worum es geht | type | status |", "|---|---|---|---|"] + rows


def replace_between(text, start, end, body_lines):
    si, ei = text.find(start), text.find(end)
    if si == -1 or ei == -1 or ei < si:
        return None
    return text[:si] + start + "\n" + "\n".join(body_lines) + "\n" + end + text[ei + len(end):]


def collect_nachfragen(bundle_dir):
    items = []
    for root, dirs, files in os.walk(bundle_dir):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        for name in sorted(files):
            if not name.endswith(".md") or name in RESERVED:
                continue
            full = os.path.join(root, name)
            try:
                with open(full, "r", encoding="utf-8") as f:
                    text = CODE_RE.sub("", f.read())
            except (IOError, OSError, UnicodeDecodeError):
                continue
            rel = os.path.relpath(full, bundle_dir).replace(os.sep, "/")
            for m in NACHFRAGEN_RE.finditer(text):
                items.append({"file": rel, "frage": " ".join(m.group(1).split())})
    return items


def process(bundle_dir, write, rueckfragen=True):
    bundle_dir = os.path.abspath(bundle_dir)
    results = []
    for root, dirs, files in os.walk(bundle_dir):
        dirs[:] = sorted(d for d in dirs if not d.startswith("."))
        if "index.md" not in files:
            continue
        idx = os.path.join(root, "index.md")
        try:
            with open(idx, "r", encoding="utf-8") as f:
                text = f.read()
        except (IOError, OSError, UnicodeDecodeError):
            continue
        if START not in text:
            continue
        rows = concept_rows(root)
        new_text = replace_between(text, START, END, rows)
        changed = new_text is not None and new_text != text
        if write and changed:
            with open(idx, "w", encoding="utf-8") as f:
                f.write(new_text)
        results.append({"index": os.path.relpath(idx, bundle_dir), "concepts": sum(r.startswith("| [") for r in rows),
                        "changed": changed, "rows": rows})

    nachfragen = collect_nachfragen(bundle_dir) if rueckfragen else []
    root_idx = os.path.join(bundle_dir, "index.md")
    offen_changed = False
    if rueckfragen and os.path.exists(root_idx):
        with open(root_idx, "r", encoding="utf-8") as f:
            text = f.read()
        lines = [f"- [ ] {n['frage']} — [{n['file']}]({n['file']})" for n in nachfragen] or ["_(keine)_"]
        new_text = replace_between(text, OFFEN_START, OFFEN_END, lines)
        offen_changed = new_text is not None and new_text != text
        if write and offen_changed:
            with open(root_idx, "w", encoding="utf-8") as f:
                f.write(new_text)

    return {
        "bundle": bundle_dir,
        "mode": "write" if write else "dry-run",
        "indexes_processed": len(results),
        "indexes_changed": sum(1 for r in results if r["changed"]),
        "nachfragen": nachfragen,
        "nachfragen_changed": offen_changed,
        "rueckfragen_aktualisiert": rueckfragen,
        "results": results,
    }


def build_sample_bundle(base):
    root = os.path.join(base, "beispiel")
    os.makedirs(os.path.join(root, "04-kunden"), exist_ok=True)
    with open(os.path.join(root, "index.md"), "w", encoding="utf-8") as f:
        f.write("# Beispiel\n\n## Offene Rückfragen\n\n" + OFFEN_START + "\n" + OFFEN_END + "\n")
    with open(os.path.join(root, "04-kunden", "index.md"), "w", encoding="utf-8") as f:
        f.write("# Schlüsselkunden\n\n" + START + "\n" + END + "\n")
    with open(os.path.join(root, "04-kunden", "mueller-maschinenbau.md"), "w", encoding="utf-8") as f:
        f.write("---\ntype: Kundenprofil\ntitle: Müller Maschinenbau\ndescription: Größter Stammkunde seit 1994\n"
                "status: entwurf\n---\n\n# Müller Maschinenbau\n\n"
                "Rabattabsprache von 2015. [NACHFRAGEN: Gilt die Absprache noch, und steht sie irgendwo schriftlich?]\n")
    return root


def render_text(r):
    out = ["=" * 64, "INDEX-GENERATOR (WISSENSORDNER)", f"Ordner: {r['bundle']}",
           f"Modus: {r['mode']}   index.md verarbeitet: {r['indexes_processed']}   geändert: {r['indexes_changed']}",
           "=" * 64]
    for item in r["results"]:
        flag = "ÄNDERUNG" if item["changed"] else "ok"
        out.append(f"\n[{flag}] {item['index']}  ({item['concepts']} Thema/Themen)")
        out += [f"    {row}" for row in item["rows"]]
    flag = "ÄNDERUNG" if r["nachfragen_changed"] else "ok"
    if not r.get("rueckfragen_aktualisiert", True):
        out.append("\n[übersprungen] Offene Rückfragen (--ohne-rueckfragen): Liste im Stamm-index.md von Hand pflegen.")
    else:
        out.append(f"\n[{flag}] Offene Rückfragen im Stamm-index.md: {len(r['nachfragen'])}")
        out += [f"    - {n['frage']}  ({n['file']})" for n in r["nachfragen"]]
    if r["mode"] == "dry-run":
        out.append("\n(Probelauf: nichts gespeichert. Mit --write anwenden.)")
    return "\n".join(out)


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    p = argparse.ArgumentParser(description="Erneuert die Übersichten eines Wissensordners.",
                                formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    p.add_argument("path", nargs="?", help="Wissensordner (weggelassen = eingebautes Beispiel)")
    p.add_argument("--sample", action="store_true", help="Eingebautes Beispiel verwenden")
    p.add_argument("--write", action="store_true", help="Änderungen speichern (Standard: Probelauf)")
    p.add_argument("--ohne-rueckfragen", action="store_true",
                   help="Liste 'Offene Rückfragen' nicht anfassen (für Teilkopien im SharePoint-Modus)")
    p.add_argument("--output", choices=("text", "json"), default="text")
    args = p.parse_args()

    if args.path and not args.sample:
        if not os.path.isdir(args.path):
            print(f"Fehler: kein Ordner: {args.path}", file=sys.stderr)
            return 2
        result = process(args.path, args.write, not args.ohne_rueckfragen)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            result = process(build_sample_bundle(tmp), args.write, not args.ohne_rueckfragen)
            result["bundle"] = "<eingebautes Beispiel>"

    print(json.dumps(result, indent=2, ensure_ascii=False) if args.output == "json" else render_text(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
