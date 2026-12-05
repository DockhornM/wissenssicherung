# Wissenssicherung im Mittelstand

Ein KI-Skill, der das Erfahrungswissen des Seniorchefs oder einer anderen Schlüsselperson sichert, bevor es mit dem Ruhestand oder der Übergabe verloren geht. Die KI führt dazu Interviews in mehreren Sitzungen, oder sie verarbeitet Transkripte von Gesprächen, die ohne KI aufgenommen wurden. Das Ergebnis ist ein **Firmenhandbuch**: ein Ordner mit verlinkten Textdateien, je Thema eine Datei, lesbar für Nachfolger, neue Geschäftsführer und KI-Assistenten.

Es gibt zwei Fassungen: eine für **Claude** und eine für **Microsoft 365 Copilot**.

**Inhalt dieser Seite**

1. [Worum es geht](#1-worum-es-geht)
2. [Was am Ende entsteht](#2-was-am-ende-entsteht)
3. [Die 15 Themen](#3-die-15-themen)
4. [Der Ablauf](#4-der-ablauf)
5. [Interview ohne KI: der Leitfaden](#5-interview-ohne-ki-der-leitfaden)
6. [Vertraulichkeit](#6-vertraulichkeit)
7. [Fassungen und Installation](#7-fassungen-und-installation)
8. [Was in diesem Repo liegt](#8-was-in-diesem-repo-liegt)
9. [Werkzeuge](#9-werkzeuge)
10. [Stand und Grenzen](#10-stand-und-grenzen)
11. [Herkunft und Lizenz](#11-herkunft-und-lizenz)

---

## 1. Worum es geht

In vielen mittelständischen Firmen steckt das wichtigste Wissen in einem Kopf: beim Gründer, beim Inhaber, beim langjährigen Geschäftsführer. Vieles davon steht nirgends:

- **Warum** Dinge so sind, wie sie sind: die Geschichte hinter Preisen, Lieferanten und Strukturen.
- **Beziehungen**: wer bei welchem Kunden, bei der Hausbank oder beim Amt der richtige Ansprechpartner ist und was man über ihn wissen muss.
- **Ungeschriebene Regeln** und **Entscheidungsmuster**: „Wie würde der Chef entscheiden?“
- **Lehren aus Fehlern und Krisen**, die man nicht zweimal machen will.
- **Faustregeln und Handgriffe** in Kalkulation, Fertigung und Vertrieb.

Der Skill holt dieses Wissen im Gespräch heraus, ordnet es und schreibt es so auf, dass andere damit arbeiten können. Hier wird nichts neu geplant, sondern Vorhandenes gerettet.

## 2. Was am Ende entsteht

Ein **Wissensordner** mit 15 Themenordnern. Jeder Themenordner hat eine Übersicht (`index.md`) und beliebig viele Themendateien. Ganz oben liegen das Dashboard (`index.md`) und das Protokoll aller Sitzungen (`log.md`).

```text
muster-metallbau-wissen/
├── index.md                    ← Dashboard: Stand der Themen, offene Rückfragen
├── log.md                      ← Protokoll: was in welcher Sitzung dazukam
├── 00-ueberblick/
│   ├── index.md
│   └── firmenprofil.md
├── 04-kunden/
│   ├── index.md
│   └── mueller-maschinenbau.md
├── 11-entscheidungen/
│   ├── index.md
│   └── entscheidungsmuster-preise.md
└── … (insgesamt 15 Themenordner)
```

**Das Dashboard** zeigt auf einen Blick, welche Themen erledigt (✅), begonnen (🚧) oder offen (⬜) sind, schlägt die nächste Sitzung vor und sammelt automatisch alle offenen Rückfragen mit Link auf die Datei, aus der sie stammen.

**Jede Themendatei** beginnt mit einem kurzen Kopf aus Steckbriefdaten, danach folgt der Text mit Abschnitten, wörtlichen Zitaten und Links auf verwandte Dateien:

```markdown
---
type: Kundenprofil
title: Müller Maschinenbau
description: Größter Stammkunde seit 1994, ca. 18 % Umsatz, Rabattabsprache von 2015
wissensgeber: Hans Muster (Seniorchef)
quelle: Sitzung 3, 2026-12-18
vertraulichkeit: vertraulich
status: entwurf
---

# Müller Maschinenbau

## Beziehung
Die Verbindung entstand über den alten Herrn Müller, mit dem Hans Muster im selben
Schützenverein war. Heute entscheidet der Einkaufsleiter.

## Absprachen
- 5 % Rabatt auf alle Aufträge über 20.000 €, mündlich vereinbart 2015.
  [NACHFRAGEN: Gilt die Absprache noch, und steht sie irgendwo schriftlich?]

## Was ein Nachfolger wissen muss
- Müller verhandelt jedes Jahr im Januar die Preise nach. Nicht vor Weihnachten nachgeben.
- Seit der Erfahrung 2009 gilt: kein Kunde über 20 % Umsatzanteil
  (siehe [Entscheidungsmuster Preise](../11-entscheidungen/entscheidungsmuster-preise.md)).
```

**Markierungen** machen Lücken sichtbar, statt sie zu überdecken:

| Markierung | Bedeutung |
|---|---|
| `[NACHFRAGEN: …]` | Unklar oder unvollständig, kommt ins nächste Gespräch |
| `[ANNAHME]` | Vermutung, nicht vom Wissensgeber bestätigt |
| `[VERTRAULICH]` | Sensible Aussage, nur für einen engen Kreis |

Die Links zwischen den Dateien bilden das eigentliche Netz des Wissens: Wo ein Kunde, eine Person oder ein Ereignis in einer anderen Datei vorkommt, wird verlinkt. Technisch ist der Ordner ein OKF-Bundle (Open Knowledge Format). Das muss der Seniorchef nicht wissen; für ihn heißt es „Ihr Firmenhandbuch“.

Ein vollständiges kleines Beispiel liegt in [`claude/wissenssicherung/assets/beispiel-ordner/`](claude/wissenssicherung/assets/beispiel-ordner/).

## 3. Die 15 Themen

| Nr. | Ordner | Was gesichert wird |
|---|---|---|
| 0 | `00-ueberblick` | Person, Anlass der Sicherung, Firmenprofil, Glossar der Firmensprache |
| 1 | `01-geschichte` | Firmengeschichte und das Warum hinter heutigen Strukturen |
| 2 | `02-werte-und-regeln` | Haltung, ungeschriebene Regeln, Tabus |
| 3 | `03-strategie-und-markt` | Geschäftsmodell, Markt, Wettbewerber |
| 4 | `04-kunden` | Schlüsselkunden, ihre Geschichte, Ansprechpartner, Eigenheiten |
| 5 | `05-lieferanten-und-partner` | Lieferanten, Subunternehmer, Kooperationen |
| 6 | `06-netzwerk` | Hausbank, Steuerberater, Behörden, Verbände, Region |
| 7 | `07-leistungen-und-kalkulation` | Produkte, Leistungen, Preisfindung, Faustregeln |
| 8 | `08-ablaeufe` | Kritische Abläufe, Handgriffe, Werkzeuge |
| 9 | `09-finanzen` | Finanzierung, Kennzahlen, Liquidität, Risiken |
| 10 | `10-personal` | Organisation, Schlüsselpersonen, Führung |
| 11 | `11-entscheidungen` | Entscheidungsmuster: „Wie würde er entscheiden?“ |
| 12 | `12-krisen-und-lehren` | Krisen, Fehler und was daraus gelernt wurde |
| 13 | `13-recht-und-pflichten` | Verträge, Genehmigungen, Fristen, Haftung |
| 14 | `14-uebergabe` | Was noch fehlt, wer was übernimmt, offene Punkte, Vermächtnis |

Die Reihenfolge ist ein Vorschlag. Der Chef bestimmt, worüber gesprochen wird; die KI sortiert das Gesagte danach ein. Ziel, Leitfragen und erzeugte Dateien je Thema stehen in [`references/phasen_playbook.md`](claude/wissenssicherung/references/phasen_playbook.md).

## 4. Der Ablauf

### Überblick

```mermaid
flowchart TD
    A[Start: Firmenname, Wissensgeber, Speicherort] --> B[Leeren Wissensordner anlegen]
    B --> C{Wie wird gesprochen?}
    C -->|Live mit der KI| D[KI stellt Fragen,<br/>Chef erzählt]
    C -->|Ohne KI, aufgezeichnet| E[Gespräch nach Leitfaden,<br/>Transkript hochladen]
    D --> F[KI fasst zusammen:<br/>„Was ich daraus mache“]
    E --> F
    F --> G{Bestätigt?}
    G -->|Nein, korrigieren| F
    G -->|Ja| H[Dateien schreiben,<br/>Lücken markieren]
    H --> I[Sitzungsende: Protokoll, Prüfung,<br/>Dashboard und Rückfragen erneuern]
    I --> J{Alle Themen erledigt?}
    J -->|Nein| K[Nächste Sitzung:<br/>Stand lesen, weitermachen]
    K --> C
    J -->|Ja| L[Thema 14: Übergabe,<br/>Durchsicht durch den Wissensgeber]
```

### Erste Sitzung

1. Die KI erklärt in zwei Sätzen, was entsteht: ein Firmenhandbuch mit dem Wissen von [Person], Thema für Thema, über mehrere Sitzungen.
2. Sie klärt, wer am Gerät sitzt (der Seniorchef selbst, ein Nachfolger, eine Assistenz) und ob live gesprochen oder ein Transkript verarbeitet wird.
3. Sie fragt nach Firmenname, Name des Wissensgebers und Speicherort und legt den leeren Wissensordner an.
4. Sie beginnt mit Thema 0 (Auftakt), stellt höchstens drei bis fünf Fragen und wartet auf die Antworten.

### Jede Sitzung, Thema für Thema

| Schritt | Was passiert |
|---|---|
| Ankündigen | Die KI nennt das Thema in einem Satz. |
| Fragen und zuhören | Geschichten statt Abfragen: „Erzählen Sie von einem Mal, als Sie einen Auftrag abgelehnt haben. Warum?“ Eine Frage nach der anderen, Fäden aufgreifen. |
| Zusammenfassen | Am Ende des Themenblocks: was festgehalten wird und in welchen Dateien. |
| Bestätigen | Erst nach „passt so“ wird geschrieben. |
| Schreiben | Dateien anlegen oder ergänzen, Zitate wörtlich, Lücken markiert, nichts dazuerfunden. |
| Aktualisieren | Status im Dashboard, Eintrag im Protokoll. |

Eine Sitzung dauert 45 bis 90 Minuten. Am Ende prüft die KI den Ordner auf Formfehler und tote Links, erneuert alle Übersichten und die Liste der offenen Rückfragen, nennt den Stand und schlägt die nächste Sitzung vor.

### Folgesitzungen

Bei jedem neuen Aufruf liest die KI zuerst das Dashboard, nennt kurz den Stand (erledigte Themen, Zahl der offenen Rückfragen) und schlägt vor, womit es weitergeht: mit dem nächsten Thema oder mit den Rückfragen.

### Transkripte verarbeiten

Liegt ein Mitschnitt, ein Transkript oder eine Gesprächsnotiz vor:

1. Die KI liest alles und ordnet die Aussagen den Themen und Dateien zu.
2. Sie zeigt eine Liste „Was ich daraus mache“ (Datei, Art, Kernaussage).
3. Nach Bestätigung schreibt sie die Dateien; als Quelle steht das Gesprächsdatum im Dateikopf.
4. Zum Schluss gibt sie die offenen Rückfragen als Fragenliste fürs nächste Gespräch aus, nach Themen geordnet.

Dabei gelten feste Regeln:

- **„Das bitte nicht aufschreiben“**: Die Stelle wird ganz weggelassen, auch nicht zusammengefasst.
- **„Das ist vertraulich“**: Die Aussage wird als `[VERTRAULICH]` markiert, die Datei mindestens als `vertraulich` eingestuft.
- **Ansagen des Interviewers** („Wir kommen jetzt zu …“) helfen beim Zuordnen. Seine eigenen Ergänzungen werden getrennt gekennzeichnet und nicht dem Chef zugeschrieben.
- **Unklarer Sprecher**: Die KI ordnet aus dem Zusammenhang zu; wo das nicht sicher geht, setzt sie eine Rückfrage.
- **Aussagen über Personen**, zu denen nicht nachgefragt werden konnte, werden vorläufig aufgenommen und zur Rückfrage markiert.

### Vorschlag für die Gesprächsfolge

| Gespräch | Themen |
|---|---|
| 1 | 0 Auftakt, 1 Firmengeschichte, 2 Werte und Regeln |
| 2 | 3 Strategie und Markt |
| 3 | 4 Schlüsselkunden (oft zwei Gespräche) |
| 4 | 5 Lieferanten und Partner, 6 Netzwerk |
| 5 | 7 Leistungen und Kalkulation, 8 Abläufe |
| 6 | 9 Finanzen |
| 7 | 10 Personal und Führung |
| 8 | 11 Entscheidungsmuster, 12 Krisen und Lehren |
| 9 | 13 Recht und Pflichten, 14 Übergabe |

Dazu kommen Gespräche für offene Rückfragen.

### Wer bestätigt?

Bestätigen, damit die Arbeit weitergeht, darf jeder, der am Gerät sitzt, auch ein Nachfolger oder eine Assistenz. Den Status `bestaetigt` bekommt eine Datei aber nur, wenn der Wissensgeber selbst sie gesehen hat; bis dahin bleibt sie `entwurf`. Gute Gelegenheit dafür ist das Ende einer Sitzung: die Entwürfe kurz vorlesen oder zeigen.

## 5. Interview ohne KI: der Leitfaden

Nicht jeder Seniorchef will mit einer KI sprechen. Dann führt eine Vertrauensperson das Gespräch, ein normales Transkriptionsprogramm nimmt auf (Teams, Word, Diktier-App), und das Transkript wird danach beim Skill hochgeladen.

Der [Interviewleitfaden](claude/wissenssicherung/assets/interviewleitfaden.md) enthält:

- **So funktioniert es**: Aufnehmen, als `.docx`, `.txt` oder `.vtt` speichern, hochladen, die Zusammenfassung prüfen.
- **Vor dem Gespräch**: Einverständnis, ein von der Firma freigegebenes Programm, Raum und Mikrofon.
- **Ansagen für die Aufnahme**: zu Beginn Datum, Namen und Thema; Themenwechsel ansagen; Namen und Zahlen wiederholen; „vertraulich“ und „bitte nicht aufschreiben“ laut sagen.
- **Wie Sie fragen**: Geschichten statt Abfragen, mit einer Tabelle „Statt … lieber …“ und Nachfragen wie „Woran erkennen Sie das?“ oder „Wer weiß das außer Ihnen?“.
- **Alle Fragen zu den 15 Themen** zum Abhaken, jeweils mit Nachfragen und Hinweisen.
- **Fragen für zwischendurch**, wenn das Gespräch stockt.
- **Nach dem Gespräch**: Dateiname, Text zum Hochladen, Aufnahme löschen.
- **Anhang**: Vorschlag für den Einverständnistext und ein einseitiger Spickzettel für den Tisch.

Die KI kann den Leitfaden auch selbst ausgeben, auf Wunsch nur für ein Thema.

## 6. Vertraulichkeit

Ein solcher Ordner enthält Sensibles: Einschätzungen zu Mitarbeitern, Konditionen, Familienkonflikte, Steuerthemen. Deshalb:

- Jede Datei trägt eine Einstufung: `intern`, `vertraulich` oder `streng-vertraulich`. Persönliche Einschätzungen zu Mitarbeitern sind immer mindestens `vertraulich`.
- Bei Aussagen über Personen fragt die KI nach, ob sie so festgehalten werden sollen.
- Am Ende der ersten Sitzung weist sie darauf hin, dass der Ordner wie Personal- und Geschäftsunterlagen geschützt abgelegt werden muss.
- In der Copilot-Fassung mit SharePoint arbeitet der Agent nur im eingerichteten Ordner, gibt nie etwas frei und löscht nichts ohne ausdrückliches Ja.

## 7. Fassungen und Installation

| | Claude | Microsoft 365 Copilot |
|---|---|---|
| Version | 1.1.0 | 1.2.0-copilot |
| Ordner | [`claude/`](claude/) | [`copilot/`](copilot/) |
| Wo der Wissensordner liegt | dauerhaft auf dem Rechner | direkt in einem geschützten SharePoint-Ordner oder als ZIP-Datei in OneDrive/SharePoint |
| Zusätzlich | – | Packen und Entpacken per Skript, Weg ohne Skripte, optional Word-Fassung zum Gegenlesen |

Inhaltlich sind beide gleich: dieselben Themen, dasselbe Dateiformat, dieselben Regeln für Transkripte.

### Claude

Den Ordner `claude/wissenssicherung` nach `~/.claude/skills/` kopieren, oder [`claude/wissenssicherung.zip`](claude/wissenssicherung.zip) in der Claude-App als Skill hochladen. Danach genügt ein Satz wie „Ich möchte das Wissen unseres Seniorchefs sichern.“

### Copilot

Copilot hat zwischen zwei Sitzungen keinen eigenen Speicher für den Wissensordner. Deshalb gibt es zwei Arbeitsweisen:

- **ZIP-Modus**: Der Ordner liegt als ZIP-Datei in OneDrive oder SharePoint. Zu Beginn jeder Sitzung wird sie hochgeladen, am Ende packt der Skill eine neue ZIP mit Datum zum Herunterladen.
- **SharePoint-Modus**: Hat der Agent ein Werkzeug zum Lesen und Schreiben in SharePoint, arbeitet er direkt im geschützten Ordner und speichert nach jedem bestätigten Themenblock. Ablauf in [`references/sharepoint_modus.md`](copilot/wissenssicherung/references/sharepoint_modus.md).

Installationswege:

- **Persönlich in Copilot Chat**: Agents → More agents → Pfeil neben „Add“ → „Upload skill“ → [`copilot/wissenssicherung-copilot.zip`](copilot/wissenssicherung-copilot.zip) hochladen.
- **Als Agent für mehrere Personen**: im Agent Builder einen Agenten anlegen und die ZIP-Datei als Skill hinzufügen.
- **Als Agent mit geschütztem SharePoint-Ordner**: in Copilot Studio nach der [Einrichtungsanleitung](copilot/EINRICHTUNG_SHAREPOINT_AGENT.md). Sie ist für die IT gedacht: Vorbereitung der Bibliothek, Agent anlegen, drei Werkzeugvarianten, Testfälle, Betrieb, Vorlage für die Agent-Anweisungen und Checkliste.

## 8. Was in diesem Repo liegt

```text
claude/
├── wissenssicherung/
│   ├── SKILL.md                      Hauptanweisung für die KI
│   ├── references/
│   │   ├── phasen_playbook.md        die 15 Themen: Ziel, Leitfragen, Dateien
│   │   ├── interviewtechnik.md       Fragen für verborgenes Wissen, schwierige Gesprächslagen
│   │   ├── typ_vokabular.md          Ordner, Dateiarten, Dateinamen
│   │   └── okf_konformitaet.md       Formatregeln und Prüfliste
│   ├── scripts/
│   │   ├── scaffold_bundle.py        legt den leeren Wissensordner an
│   │   ├── okf_linter.py             prüft Form, Einstufungen und Links
│   │   └── index_generator.py        erneuert Übersichten und offene Rückfragen
│   └── assets/
│       ├── frontmatter_vorlage.md    Vorlage für eine Themendatei
│       ├── interviewleitfaden.md     Leitfaden für Gespräche ohne KI
│       └── beispiel-ordner/          fiktives Beispiel „Muster Metallbau“
└── wissenssicherung.zip              Skill zum Hochladen in die Claude-App

copilot/
├── wissenssicherung/                 wie oben, plus:
│   ├── references/sharepoint_modus.md   direkt im SharePoint-Ordner arbeiten
│   └── scripts/bundle_zip.py            Wissensordner packen und entpacken
├── wissenssicherung-copilot.zip      Skill zum Hochladen in Copilot
└── EINRICHTUNG_SHAREPOINT_AGENT.md   Anleitung für die IT
```

## 9. Werkzeuge

Die Skripte brauchen nur Python ohne Zusatzpakete. Die KI ruft sie selbst auf; von Hand geht es so:

```bash
# Leeren Wissensordner anlegen: 15 Themenordner, Dashboard, Protokoll
python scripts/scaffold_bundle.py "Muster GmbH" --wissensgeber "Hans Muster" --out ./muster-gmbh-wissen

# Prüfen: Dateiart vorhanden, Einstufung gültig, Links funktionieren
python scripts/okf_linter.py ./muster-gmbh-wissen

# Übersichten und Liste der offenen Rückfragen erneuern
python scripts/index_generator.py ./muster-gmbh-wissen --write

# Nur Copilot: Wissensordner packen und entpacken
python scripts/bundle_zip.py packen ./muster-gmbh-wissen --out Muster-GmbH-Wissen_2026-12-18.zip
python scripts/bundle_zip.py entpacken Muster-GmbH-Wissen_2026-12-18.zip --out ./muster-gmbh-wissen
```

ZIP-Dateien des Skills neu erzeugen:

```bash
cd claude && zip -r wissenssicherung.zip wissenssicherung -x '*.DS_Store' '*__pycache__*'
cd copilot/wissenssicherung && zip -r ../wissenssicherung-copilot.zip . -x '*.DS_Store' '*__pycache__*'
```

## 10. Stand und Grenzen

- Claude-Fassung: Die Skripte sind getestet, der Beispielordner besteht die Prüfung. Ein Einsatz mit einem echten Seniorchef steht noch aus.
- Die Copilot-Fassung und der SharePoint-Agent sind nach der Microsoft-Dokumentation gebaut, aber **nicht in einem echten Microsoft-365-Mandanten getestet**. Vor dem Einsatz die Testfälle aus der Einrichtungsanleitung durchgehen.
- Die KI ersetzt nicht das Gegenlesen: Erst wenn der Wissensgeber eine Datei gesehen hat, gilt sie als bestätigt.
- Was nicht gesagt wurde, steht nicht im Ordner. Lücken sind markiert, nicht gefüllt.

## 11. Herkunft und Lizenz

Abgeleitet vom Skill [`arquiteto-de-empresa`](https://github.com/alirezarezvani/claude-skills/tree/main/c-level-advisor/skills/arquiteto-de-empresa) (Autor: leoal) aus der Sammlung [C-Level Advisor Skills](https://github.com/alirezarezvani/claude-skills/tree/main/c-level-advisor) von Alireza Rezvani (MIT-Lizenz), ins Deutsche übertragen und für Wissenssicherung und Nachfolge im Mittelstand umgebaut. Lizenz: MIT, siehe [`LICENSE`](LICENSE).
