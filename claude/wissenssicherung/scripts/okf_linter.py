#!/usr/bin/env python3
"""okf_linter.py — Prüft einen Wissensordner (OKF-Bundle) auf Formatfehler.

Geprüfte Regeln (siehe references/okf_konformitaet.md):
  1. Jede Themendatei (.md außer index.md/log.md) hat Frontmatter mit nicht leerem `type`.  [FEHLER]
  2. `type` gehört zum Vokabular (references/typ_vokabular.md).                             [WARNUNG]
  3. index.md / log.md haben KEIN `type`.                                                    [FEHLER]
  4. Relative Markdown-Links (.md) zeigen auf existierende Dateien.                          [FEHLER]
  5. Jeder Ordner mit Themendateien hat eine index.md.                                       [WARNUNG]
  6. `vertraulichkeit` hat, falls gesetzt, einen gültigen Wert.                              [WARNUNG]

Exit-Code 0 ohne FEHLER (Warnungen zählen nicht). Deterministisch, nur Standardbibliothek.

Verwendung:
    python okf_linter.py                     # prüft ein eingebautes Beispiel (PASS)
    python okf_linter.py ./muster-wissen
    python okf_linter.py ./muster-wissen --output json
"""

import argparse
import json
import os
import re
import sys
import tempfile

VALID_TYPES = {
    "Firmenprofil", "Personenprofil", "Glossar", "Chronik", "Hintergrund", "Werte", "Regel",
    "Geschäftsmodell", "Marktwissen", "Wettbewerber", "Strategie", "Kundenprofil",
    "Partnerprofil", "Kontakt", "Leistung", "Kalkulationswissen", "Prozess",
    "Arbeitsanweisung", "Leitfaden", "Kennzahl", "Finanzwissen", "Organisation",
    "Entscheidungsmuster", "Fallbeispiel", "Lehre", "Rechtsdokument", "Frist",
    "Übergabeplan", "Offener Punkt",
}
VALID_VERTRAULICHKEIT = {"intern", "vertraulich", "streng-vertraulich"}

RESERVED = {"index.md", "log.md"}
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)\s]+?\.md)(?:#[^)]*)?\)")
CODE_RE = re.compile(r"```.*?```|`[^`\n]*`", re.S)


def parse_frontmatter(text):
    """Gibt (hat_frontmatter, dict) zurück. Minimaler Parser für Schlüssel: Wert der obersten Ebene."""
    if not text.startswith("---"):
        return False, {}
    end = text.find("\n---", 3)
    if end == -1:
        return False, {}
    fm = {}
    for line in text[3:end].strip("\n").splitlines():
        if line and not line.startswith((" ", "\t", "#")) and ":" in line:
            key, _, val = line.partition(":")
            val = val.split(" #", 1)[0]
            fm[key.strip()] = val.strip().strip('"').strip("'")
    return True, fm


def lint(bundle_dir):
    findings = []
    bundle_dir = os.path.abspath(bundle_dir)

    md_files, dirs_with_concepts = [], set()
    for root, dirs, files in os.walk(bundle_dir):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for name in files:
            if name.endswith(".md"):
                full = os.path.join(root, name)
                md_files.append(full)
                if name not in RESERVED:
                    dirs_with_concepts.add(root)

    for full in sorted(md_files):
        rel = os.path.relpath(full, bundle_dir)
        name = os.path.basename(full)
        try:
            with open(full, "r", encoding="utf-8") as f:
                text = f.read()
        except (IOError, OSError, UnicodeDecodeError) as e:
            findings.append({"severity": "error", "rule": "read", "path": rel, "detail": str(e)})
            continue

        has_fm, fm = parse_frontmatter(text)
        if name in RESERVED:
            if has_fm and fm.get("type"):
                findings.append({"severity": "error", "rule": "reserved_without_type", "path": rel,
                                 "detail": f"{name} ist reserviert und darf kein `type` haben"})
        else:
            tp = fm.get("type", "").strip() if has_fm else ""
            if not tp:
                findings.append({"severity": "error", "rule": "type_required", "path": rel,
                                 "detail": "Themendatei ohne `type` im Frontmatter"})
            elif tp not in VALID_TYPES:
                findings.append({"severity": "warning", "rule": "type_unknown", "path": rel,
                                 "detail": f"`type: {tp}` steht nicht im Vokabular"})
            vt = fm.get("vertraulichkeit", "").strip()
            if vt and vt not in VALID_VERTRAULICHKEIT:
                findings.append({"severity": "warning", "rule": "vertraulichkeit_unknown", "path": rel,
                                 "detail": f"`vertraulichkeit: {vt}` ungültig (intern | vertraulich | streng-vertraulich)"})

        body = CODE_RE.sub("", text)
        for m in LINK_RE.finditer(body):
            target = m.group(1)
            if target.startswith(("http://", "https://")):
                continue
            resolved = os.path.normpath(os.path.join(os.path.dirname(full), target))
            if not os.path.exists(resolved):
                findings.append({"severity": "error", "rule": "broken_link", "path": rel,
                                 "detail": f"Link auf nicht existierende Datei: {target}"})

    for d in sorted(dirs_with_concepts):
        if d != bundle_dir and not os.path.exists(os.path.join(d, "index.md")):
            findings.append({"severity": "warning", "rule": "index_missing",
                             "path": os.path.relpath(d, bundle_dir),
                             "detail": "Ordner mit Themendateien ohne index.md"})

    errors = [f for f in findings if f["severity"] == "error"]
    warnings = [f for f in findings if f["severity"] == "warning"]
    return {
        "bundle": bundle_dir,
        "md_files": len(md_files),
        "errors": len(errors),
        "warnings": len(warnings),
        "findings": findings,
        "verdict": "PASS" if not errors else "FAIL",
    }


def build_sample_bundle(base):
    """Kleiner, konformer Beispielordner zur Demonstration."""
    root = os.path.join(base, "beispiel")
    os.makedirs(os.path.join(root, "00-ueberblick"), exist_ok=True)
    files = {
        "index.md": "# Beispiel\n\n[Überblick](00-ueberblick/index.md)\n",
        "log.md": "# Protokoll\n\n## 2026-01-01T00:00:00Z — angelegt\n",
        "00-ueberblick/index.md": "# Überblick\n\n[Firmenprofil](firmenprofil.md)\n",
        "00-ueberblick/firmenprofil.md": ("---\ntype: Firmenprofil\ntitle: Firmenprofil\n"
                                          "vertraulichkeit: intern\n---\n\n# Firmenprofil\n\n"
                                          "Zurück zum [Index](index.md).\n"),
    }
    for rel, content in files.items():
        with open(os.path.join(root, rel), "w", encoding="utf-8") as f:
            f.write(content)
    return root


def render_text(r):
    out = ["=" * 64, "WISSENSORDNER-PRÜFUNG (OKF-LINTER)", f"Ordner: {r['bundle']}",
           f".md-Dateien: {r['md_files']}   Fehler: {r['errors']}   Warnungen: {r['warnings']}", "=" * 64]
    if not r["findings"]:
        out.append("  Keine Probleme gefunden.")
    for f in r["findings"]:
        tag = "FEHLER" if f["severity"] == "error" else "WARNG "
        out.append(f"  [{tag}] {f['rule']:24s} {f['path']}: {f['detail']}")
    out += ["-" * 64, f"Ergebnis: {r['verdict']}"]
    return "\n".join(out)


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    p = argparse.ArgumentParser(description="Prüft einen Wissensordner auf OKF-Konformität.",
                                formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    p.add_argument("path", nargs="?", help="Wissensordner (weggelassen = eingebautes Beispiel)")
    p.add_argument("--sample", action="store_true", help="Eingebautes Beispiel prüfen")
    p.add_argument("--output", choices=("text", "json"), default="text")
    args = p.parse_args()

    if args.path and not args.sample:
        if not os.path.isdir(args.path):
            print(f"Fehler: kein Ordner: {args.path}", file=sys.stderr)
            return 2
        result = lint(args.path)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            result = lint(build_sample_bundle(tmp))
            result["bundle"] = "<eingebautes Beispiel>"

    print(json.dumps(result, indent=2, ensure_ascii=False) if args.output == "json" else render_text(result))
    return 0 if result["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
