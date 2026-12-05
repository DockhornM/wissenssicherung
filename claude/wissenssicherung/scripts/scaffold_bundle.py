#!/usr/bin/env python3
"""scaffold_bundle.py — Legt das Gerüst eines Wissensordners (OKF-Bundle) zur Wissenssicherung an.

Erzeugt die 15 Phasenordner mit je einer `index.md`, das Stamm-`index.md`
(Dashboard: Firmendaten, Phasenstatus, offene Rückfragen) und das Stamm-`log.md`.
Reservierte Dateien (index.md / log.md) erhalten gemäß OKF KEIN `type`.

Deterministisch, keine LLM-Aufrufe, nur Standardbibliothek.

Verwendung:
    python scaffold_bundle.py                                  # Vorschau für "Muster GmbH"
    python scaffold_bundle.py "Muster GmbH" --wissensgeber "Hans Muster" --out ./muster-wissen
    python scaffold_bundle.py "Muster GmbH" --out ./muster-wissen --dry-run --output json
"""

import argparse
import datetime
import json
import os
import re
import sys
import unicodedata

# (Ordner, Bereich, Zweck)
FOLDERS = [
    ("00-ueberblick", "Auftakt und Überblick",
     "Firmenprofil, Wissensgeber, Anlass der Wissenssicherung und Glossar der hausinternen Begriffe."),
    ("01-geschichte", "Firmengeschichte",
     "Chronik, Wendepunkte und die Gründe hinter heutigen Strukturen."),
    ("02-werte-und-regeln", "Werte und Regeln",
     "Gelebte Haltung, ungeschriebene Regeln und Tabus."),
    ("03-strategie-und-markt", "Strategie und Markt",
     "Geschäftsmodell, Marktposition, Wettbewerber und Ausblick."),
    ("04-kunden", "Schlüsselkunden",
     "Profile der wichtigsten Kunden mit Beziehungsgeschichte, Absprachen und Fallstricken."),
    ("05-lieferanten-und-partner", "Lieferanten und Partner",
     "Kritische Lieferanten, Subunternehmer und Kooperationen."),
    ("06-netzwerk", "Netzwerk",
     "Hausbank, Berater, Behörden, Verbände und Notfallkontakte."),
    ("07-leistungen-und-kalkulation", "Leistungen und Kalkulation",
     "Produkte und Leistungen, Faustregeln der Kalkulation, Warnsignale bei Angeboten."),
    ("08-ablaeufe", "Abläufe",
     "Kritische Prozesse, Handgriffe, Werkzeuge und Notfallplan."),
    ("09-finanzen", "Finanzen",
     "Kennzahlen, Finanzierung, Jahresverlauf und finanzielle Risiken."),
    ("10-personal", "Personal und Führung",
     "Organisation, Schlüsselpersonen und Führungsgrundsätze."),
    ("11-entscheidungen", "Entscheidungsmuster",
     "Wie entschieden wird: Kriterien, Gewichtung und erzählte Fälle."),
    ("12-krisen-und-lehren", "Krisen und Lehren",
     "Schwere Zeiten, teure Fehler und was daraus gelernt wurde."),
    ("13-recht-und-pflichten", "Recht und Pflichten",
     "Verträge, Genehmigungen, Fristen und mündliche Zusagen."),
    ("14-uebergabe", "Übergabe",
     "Übergabeplan, offene Punkte und das Vermächtnis des Wissensgebers."),
]

OFFEN_START = "<!-- ws:offen:start -->"
OFFEN_END = "<!-- ws:offen:end -->"
INDEX_START = "<!-- okf:index:start -->"
INDEX_END = "<!-- okf:index:end -->"


def slugify(name):
    """Kleinbuchstaben, Umlaute ausgeschrieben, Bindestrich statt Leerzeichen."""
    repl = {"ä": "ae", "ö": "oe", "ü": "ue", "Ä": "ae", "Ö": "oe", "Ü": "ue", "ß": "ss"}
    name = "".join(repl.get(c, c) for c in name)
    nfkd = unicodedata.normalize("NFKD", name)
    ascii_only = "".join(c for c in nfkd if not unicodedata.combining(c)).lower()
    ascii_only = re.sub(r"[^a-z0-9]+", "-", ascii_only).strip("-")
    return ascii_only or "firma"


def root_index(name, wissensgeber):
    rows = "\n".join(
        f"| {i} | [{label}]({slug}/index.md) | ⬜ | |" for i, (slug, label, _) in enumerate(FOLDERS)
    )
    return (
        f"# {name} — Wissensordner\n\n"
        "Gesichertes Erfahrungswissen aus Interviews. Jede Datei behandelt ein Thema; "
        "Zusammenhänge sind als Links hinterlegt. `index.md` und `log.md` sind Übersichten.\n\n"
        "## Firmendaten\n\n"
        f"- **Firma:** {name}\n"
        f"- **Wissensgeber:** {wissensgeber}\n"
        "- **Anlass:** _(in Phase 0 ausfüllen: Nachfolge / Ruhestand / Absicherung)_\n"
        "- **Künftige Leser:** _(in Phase 0 ausfüllen)_\n\n"
        "## Stand der Phasen\n\n"
        "| Phase | Bereich | Status | Sitzung |\n|---|---|---|---|\n"
        f"{rows}\n\n"
        "Legende: ✅ erledigt · 🚧 begonnen · ⬜ offen.\n\n"
        "**Vorschlag für die nächste Sitzung:** Phase 0 (Auftakt).\n\n"
        "## Offene Rückfragen\n\n"
        "Automatisch gesammelt aus allen `[NACHFRAGEN: …]`-Markierungen (index_generator.py).\n\n"
        f"{OFFEN_START}\n_(keine)_\n{OFFEN_END}\n"
    )


def root_log(name, now):
    return (
        f"# Sitzungsprotokoll — {name}\n\n"
        "Neuester Eintrag oben. ISO-8601-Zeitstempel.\n\n"
        f"## {now} — Wissensordner angelegt\n\n"
        "- **Was:** Gerüst mit 15 Phasenordnern von scaffold_bundle.py erzeugt.\n"
        "- **Nächster Schritt:** Sitzung 1, Phase 0 (Auftakt).\n"
    )


def folder_index(label, purpose):
    return (
        f"# {label}\n\n"
        f"{purpose}\n\n"
        "Zurück zur [Übersicht](../index.md).\n\n"
        "## Themen\n\n"
        f"{INDEX_START}\n"
        "_(noch keine Themen — die Tabelle erzeugt index_generator.py)_\n"
        f"{INDEX_END}\n"
    )


def build_plan(name, wissensgeber, now):
    files = [("index.md", root_index(name, wissensgeber)), ("log.md", root_log(name, now))]
    for slug, label, purpose in FOLDERS:
        files.append((f"{slug}/index.md", folder_index(label, purpose)))
    return files


def write_plan(out_dir, files, force):
    written, skipped = [], []
    for rel, content in files:
        dest = os.path.join(out_dir, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if os.path.exists(dest) and not force:
            skipped.append(rel)
            continue
        with open(dest, "w", encoding="utf-8") as f:
            f.write(content)
        written.append(rel)
    return written, skipped


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

    p = argparse.ArgumentParser(
        description="Legt das Gerüst eines Wissensordners zur Wissenssicherung an.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    p.add_argument("name", nargs="?", help="Firmenname (weggelassen = Vorschau mit 'Muster GmbH')")
    p.add_argument("--wissensgeber", default="Seniorchef", help="Name der Person, deren Wissen gesichert wird")
    p.add_argument("--out", help="Zielordner (Standard: ./<firma>-wissen)")
    p.add_argument("--force", action="store_true", help="Vorhandene Dateien überschreiben")
    p.add_argument("--dry-run", action="store_true", help="Nichts schreiben, nur den Plan zeigen")
    p.add_argument("--sample", action="store_true", help="Vorschau mit 'Muster GmbH' (schreibt nicht)")
    p.add_argument("--output", choices=("text", "json"), default="text")
    args = p.parse_args()

    sample_mode = args.sample or not args.name
    name = args.name or "Muster GmbH"
    dry = args.dry_run or sample_mode
    out_dir = args.out or os.path.join(".", slugify(name) + "-wissen")
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    files = build_plan(name, args.wissensgeber, now)
    if dry:
        written, skipped, action = [], [], "VORSCHAU (nichts geschrieben)"
    else:
        written, skipped = write_plan(out_dir, files, args.force)
        action = "GESCHRIEBEN"

    result = {
        "name": name,
        "wissensgeber": args.wissensgeber,
        "out_dir": out_dir,
        "action": action,
        "planned_files": [rel for rel, _ in files],
        "written": written,
        "skipped_existing": skipped,
    }

    if args.output == "json":
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print("=" * 64)
        print("WISSENSORDNER ANLEGEN")
        print(f"Firma: {name}   Wissensgeber: {args.wissensgeber}")
        print(f"Ziel: {out_dir}   [{action}]")
        print("=" * 64)
        for rel, _ in files:
            mark = "+" if (dry or rel in written) else ("=" if rel in skipped else " ")
            print(f"  [{mark}] {rel}")
        if skipped:
            print(f"\n{len(skipped)} Datei(en) beibehalten (mit --force überschreiben).")
        if dry:
            print("\n(Vorschau: nichts geschrieben. Mit Firmenname und --out ausführen.)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
