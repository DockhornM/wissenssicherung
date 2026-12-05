#!/usr/bin/env python3
"""bundle_zip.py — Packt und entpackt den Wissensordner für den Sitzungskreislauf in Copilot.

Der Wissensordner wird zwischen den Sitzungen als ZIP-Datei in OneDrive/SharePoint
aufbewahrt. Zu Sitzungsbeginn wird er entpackt, am Ende wieder gepackt.

  entpacken  ZIP → Ordner. Steckt alles in einem einzigen Oberordner (typisch, wenn die
             ZIP im Explorer/Finder erzeugt wurde), wird dieser Oberordner entfernt, sodass
             index.md direkt im Zielordner liegt. Pfade außerhalb des Ziels werden abgelehnt.
  packen     Ordner → ZIP, index.md auf oberster Ebene. Lässt Systemdateien
             (.DS_Store, Thumbs.db, __pycache__, versteckte Dateien) weg.

Deterministisch, nur Standardbibliothek, kein Netzwerk.

Verwendung:
    python bundle_zip.py entpacken Muster-GmbH-Wissen.zip --out ./muster-gmbh-wissen
    python bundle_zip.py packen ./muster-gmbh-wissen --out Muster-GmbH-Wissen_2026-12-18.zip
    python bundle_zip.py packen ./muster-gmbh-wissen            # Name mit heutigem Datum
"""

import argparse
import datetime
import json
import os
import sys
import zipfile

SKIP_NAMES = {".DS_Store", "Thumbs.db", "desktop.ini"}


def _members(zf):
    return [i for i in zf.infolist() if not i.is_dir()
            and not i.filename.startswith("__MACOSX/")
            and os.path.basename(i.filename) not in SKIP_NAMES]


def _common_top(names):
    tops = {n.split("/", 1)[0] for n in names}
    if len(tops) == 1 and all("/" in n for n in names):
        return tops.pop() + "/"
    return ""


def entpacken(zip_path, out_dir, force=False):
    if os.path.exists(out_dir) and os.listdir(out_dir) and not force:
        raise SystemExit(f"Fehler: Zielordner ist nicht leer: {out_dir} (mit --force überschreiben)")
    out_abs = os.path.abspath(out_dir)
    written = []
    with zipfile.ZipFile(zip_path) as zf:
        members = _members(zf)
        prefix = _common_top([m.filename for m in members])
        for m in members:  # erst alle Pfade prüfen, dann schreiben
            dest = os.path.abspath(os.path.join(out_abs, m.filename[len(prefix):]))
            if not dest.startswith(out_abs + os.sep):
                raise SystemExit(f"Fehler: unsicherer Pfad in der ZIP-Datei: {m.filename}")
        for m in members:
            rel = m.filename[len(prefix):]
            if not rel:
                continue
            dest = os.path.abspath(os.path.join(out_abs, rel))
            if not dest.startswith(out_abs + os.sep):
                raise SystemExit(f"Fehler: unsicherer Pfad in der ZIP-Datei: {m.filename}")
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with zf.open(m) as src, open(dest, "wb") as dst:
                dst.write(src.read())
            written.append(rel)
    return {"aktion": "entpackt", "zip": zip_path, "ordner": out_dir,
            "oberordner_entfernt": prefix.rstrip("/") or None,
            "dateien": len(written), "index_md_vorhanden": os.path.exists(os.path.join(out_dir, "index.md"))}


def packen(folder, zip_path):
    if not os.path.isfile(os.path.join(folder, "index.md")):
        raise SystemExit(f"Fehler: {folder} enthält keine index.md — ist das der Wissensordner?")
    count = 0
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(folder):
            dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d != "__pycache__")
            for name in sorted(files):
                if name.startswith(".") or name in SKIP_NAMES:
                    continue
                full = os.path.join(root, name)
                arc = os.path.relpath(full, folder).replace(os.sep, "/")
                zf.write(full, arc)
                count += 1
    return {"aktion": "gepackt", "ordner": folder, "zip": zip_path, "dateien": count,
            "groesse_bytes": os.path.getsize(zip_path)}


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    p = argparse.ArgumentParser(description="Packt und entpackt den Wissensordner als ZIP-Datei.",
                                formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("entpacken", help="ZIP-Datei in einen Ordner entpacken")
    e.add_argument("zip")
    e.add_argument("--out", required=True, help="Zielordner")
    e.add_argument("--force", action="store_true", help="Auch in einen nicht leeren Ordner entpacken")
    k = sub.add_parser("packen", help="Ordner als ZIP-Datei packen")
    k.add_argument("ordner")
    k.add_argument("--out", help="Name der ZIP-Datei (Standard: <ordner>_<datum>.zip)")
    for sp in (e, k):
        sp.add_argument("--output", choices=("text", "json"), default="text")
    args = p.parse_args()

    if args.cmd == "entpacken":
        result = entpacken(args.zip, args.out, args.force)
    else:
        today = datetime.date.today().isoformat()
        out = args.out or f"{os.path.basename(os.path.normpath(args.ordner))}_{today}.zip"
        result = packen(args.ordner, out)

    if args.output == "json":
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        for key, val in result.items():
            print(f"{key}: {val}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
