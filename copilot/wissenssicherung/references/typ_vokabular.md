# Typ-Vokabular

Jede Themendatei braucht ein `type` aus dieser Liste. Die Skripte `okf_linter.py` und `scaffold_bundle.py` enthalten genau diese Zuordnung; wer hier etwas ändert, ändert es auch dort (`VALID_TYPES` bzw. `FOLDERS`).

## Ordner, Dateien und `type`

| Ordner | Typische Dateien | `type` |
|---|---|---|
| `00-ueberblick` | `firmenprofil.md` | Firmenprofil |
| | `wissensgeber.md` | Personenprofil |
| | `glossar.md` | Glossar |
| `01-geschichte` | `chronik.md` | Chronik |
| | `wendepunkt-<jahr>-<stichwort>.md`, `warum-so.md` | Hintergrund |
| `02-werte-und-regeln` | `haltung.md` | Werte |
| | `ungeschriebene-regeln.md`, `tabus.md` | Regel |
| `03-strategie-und-markt` | `geschaeftsmodell.md` | Geschäftsmodell |
| | `marktposition.md` | Marktwissen |
| | `wettbewerber/<name>.md` | Wettbewerber |
| | `ausblick.md` | Strategie |
| `04-kunden` | `<kundenname>.md` | Kundenprofil |
| | `kundenpflege.md` | Leitfaden |
| `05-lieferanten-und-partner` | `<name>.md` | Partnerprofil |
| | `einkauf-grundsaetze.md` | Leitfaden |
| `06-netzwerk` | `hausbank.md`, `<organisation>.md`, `berater.md`, `notfallkontakte.md` | Kontakt |
| `07-leistungen-und-kalkulation` | `<leistung>.md` | Leistung |
| | `kalkulation-faustregeln.md`, `angebots-warnsignale.md` | Kalkulationswissen |
| `08-ablaeufe` | `prozess-<name>.md` | Prozess |
| | `arbeitsanweisung-<name>.md` | Arbeitsanweisung |
| | `werkzeuge-und-systeme.md`, `notfallplan.md` | Leitfaden |
| `09-finanzen` | `kennzahlen.md` | Kennzahl |
| | `finanzierung.md`, `jahresverlauf.md`, `finanzielle-risiken.md` | Finanzwissen |
| `10-personal` | `organisation.md` | Organisation |
| | `<vorname-nachname>.md` | Personenprofil |
| | `fuehrung.md` | Leitfaden |
| `11-entscheidungen` | `entscheidungsmuster-<bereich>.md` | Entscheidungsmuster |
| | `fall-<stichwort>.md` | Fallbeispiel |
| `12-krisen-und-lehren` | `krise-<jahr>-<stichwort>.md` | Fallbeispiel |
| | `lehren.md` | Lehre |
| `13-recht-und-pflichten` | `vertraege.md`, `genehmigungen.md`, `muendliche-zusagen.md` | Rechtsdokument |
| | `fristen.md` | Frist |
| `14-uebergabe` | `uebergabeplan.md` | Übergabeplan |
| | `offene-punkte.md` | Offener Punkt |
| | `vermaechtnis.md` | Werte |

## Alle gültigen `type`-Werte

Firmenprofil · Personenprofil · Glossar · Chronik · Hintergrund · Werte · Regel · Geschäftsmodell · Marktwissen · Wettbewerber · Strategie · Kundenprofil · Partnerprofil · Kontakt · Leistung · Kalkulationswissen · Prozess · Arbeitsanweisung · Leitfaden · Kennzahl · Finanzwissen · Organisation · Entscheidungsmuster · Fallbeispiel · Lehre · Rechtsdokument · Frist · Übergabeplan · Offener Punkt

Passt keiner, den nächstliegenden nehmen. Ein unbekannter `type` ergibt im Linter nur eine Warnung, kein Fehler.

## Frontmatter-Felder

| Feld | Pflicht | Inhalt |
|---|---|---|
| `type` | ja | Wert aus der Liste oben |
| `title` | empfohlen | Anzeigename |
| `description` | empfohlen | eine Zeile; erscheint in der Tabelle des Ordner-`index.md` |
| `wissensgeber` | empfohlen | wer das Wissen geliefert hat |
| `quelle` | empfohlen | Sitzung und Datum, oder Transkript-Datei |
| `vertraulichkeit` | empfohlen | `intern` · `vertraulich` · `streng-vertraulich` |
| `status` | empfohlen | `entwurf` (noch nicht gegengelesen) · `bestaetigt` (vom Wissensgeber bestätigt) |
| `timestamp` | optional | ISO 8601, letzte wesentliche Änderung |
| `tags` | optional | Liste von Stichworten |

## Dateinamen

- Kleinbuchstaben, Umlaute ausschreiben (ä→ae, ö→oe, ü→ue, ß→ss), Bindestrich statt Leerzeichen: `mueller-maschinenbau.md`.
- Rechtsformzusätze weglassen (`mueller-maschinenbau.md`, nicht `mueller-maschinenbau-gmbh.md`).
- Jahreszahl voranstellen, wo die Zeit zählt: `krise-2009-auftragseinbruch.md`.
- Jeder Ordner hat ein `index.md`. Unterordner (z. B. `wettbewerber/`) bekommen ebenfalls eines.
