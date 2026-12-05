# Wissenssicherung im Mittelstand

Skill, der das Erfahrungswissen des Seniorchefs oder einer anderen Schlüsselperson sichert. Die KI führt ein Interview in mehreren Sitzungen, oder sie verarbeitet Transkripte aufgezeichneter Gespräche. Daraus entsteht ein verlinkter Wissensordner: ein Firmenhandbuch aus Markdown-Dateien im OKF-Format, mit Übersicht (`index.md`) und Protokoll (`log.md`).

Die 15 Themen reichen von der Firmengeschichte über Schlüsselkunden, Netzwerk, Kalkulation und Entscheidungsmuster bis zur Übergabe.

## Fassungen

| Ordner | Für | Version |
|---|---|---|
| [`claude/`](claude/) | Claude (Claude Code, Claude-App) | 1.1.0 |
| [`copilot/`](copilot/) | Microsoft 365 Copilot und Copilot Studio | 1.2.0-copilot |

Inhaltlich sind beide gleich: dieselben Phasen, dasselbe Dateiformat, dieselben Regeln für Transkripte. Die Copilot-Fassung hat dazu einen ZIP-Sitzungskreislauf und einen SharePoint-Modus.

## Interview ohne KI

[`interviewleitfaden.md`](claude/wissenssicherung/assets/interviewleitfaden.md) enthält alle Fragen zu den 15 Themen, Ansagen für die Aufnahme, Fragetechnik, einen Vorschlag für die Gesprächsfolge, einen Einverständnistext und einen Spickzettel. Das Gespräch wird mit einem normalen Transkriptionsprogramm (Teams, Word, Diktier-App) aufgenommen, das Transkript danach beim Skill hochgeladen.

## Installation: Claude

Den Ordner `claude/wissenssicherung` nach `~/.claude/skills/` kopieren, oder [`claude/wissenssicherung.zip`](claude/wissenssicherung.zip) in der Claude-App als Skill hochladen.

## Installation: Copilot

Unterschiede zur Claude-Fassung:

- `SKILL.md` liegt in der ZIP-Datei auf oberster Ebene, wie Copilot es verlangt.
- Kürzere Beschreibung (444 Zeichen).
- **ZIP-Modus:** Copilot hat zwischen Sitzungen keinen eigenen Speicher für den Wissensordner. Der Ordner wird als ZIP-Datei in OneDrive oder SharePoint aufbewahrt, zu Sitzungsbeginn hochgeladen und am Ende neu gepackt (`scripts/bundle_zip.py`).
- **SharePoint-Modus:** Hat der Agent ein Werkzeug zum Lesen und Schreiben in SharePoint, arbeitet er direkt im geschützten Ordner. Ablauf in [`references/sharepoint_modus.md`](copilot/wissenssicherung/references/sharepoint_modus.md).

Wege:

- **Persönlich in Copilot Chat:** Agents → More agents → Pfeil neben „Add“ → „Upload skill“ → [`copilot/wissenssicherung-copilot.zip`](copilot/wissenssicherung-copilot.zip) hochladen.
- **Als Agent für mehrere Personen:** im Agent Builder einen Agenten anlegen und die ZIP-Datei als Skill hinzufügen.
- **Als Agent mit geschütztem SharePoint-Ordner:** in Copilot Studio nach [`copilot/EINRICHTUNG_SHAREPOINT_AGENT.md`](copilot/EINRICHTUNG_SHAREPOINT_AGENT.md). Für die IT gedacht.

In Copilot nicht praktisch getestet; Aufbau nach der Microsoft-Dokumentation („Build skills for Microsoft 365 Copilot Chat“).

## ZIP-Dateien neu erzeugen

```bash
cd claude && zip -r wissenssicherung.zip wissenssicherung -x '*.DS_Store' '*__pycache__*'
cd copilot/wissenssicherung && zip -r ../wissenssicherung-copilot.zip . -x '*.DS_Store' '*__pycache__*'
```

## Herkunft und Lizenz

Abgeleitet vom Skill `arquiteto-de-empresa` aus der Sammlung [c-level-advisor-de](https://github.com/DockhornM/c-level-advisor-de), die auf einem MIT-lizenzierten Original beruht. Lizenz: MIT, siehe [`LICENSE`](LICENSE).
