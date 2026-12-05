# Formatregeln (OKF v0.1)

Der Wissensordner folgt dem Open Knowledge Format (OKF v0.1). Dadurch kann ihn ein Mensch im Editor, in Obsidian oder auf GitHub lesen, und ein KI-Assistent kann ihn ohne Umwandlung durchsuchen und verstehen.

## Regel 1: Eine Datei, ein Thema

Jede `.md`-Datei beschreibt genau ein Thema: einen Kunden, einen Ablauf, ein Ereignis, eine Regelsammlung. Die Identität einer Datei ist ihr relativer Pfad ohne Endung:

```
04-kunden/mueller-maschinenbau.md  →  Thema „04-kunden/mueller-maschinenbau“
```

Wird eine Datei zu lang oder behandelt sie mehrere Dinge, aufteilen und verlinken.

## Regel 2: Frontmatter mit `type`

Jede Themendatei beginnt mit einem YAML-Block zwischen `---`-Zeilen. Pflicht ist nur `type`; weitere Felder sind erwünscht und werden toleriert (Liste in [`typ_vokabular.md`](typ_vokabular.md)).

```yaml
---
type: Fallbeispiel
title: Auftragseinbruch 2009
description: Wie die Firma die Finanzkrise ohne Entlassungen überstand
wissensgeber: Hans Muster
quelle: Sitzung 4, 2026-12-18
vertraulichkeit: intern
status: bestaetigt
---
```

Über `type` kann ein Assistent gezielt filtern („alle Kundenprofile“), ohne jede Datei zu lesen.

## Regel 3: Beziehungen sind Links im Text

Zusammenhänge entstehen durch normale Markdown-Links im Fließtext, relativ zum Speicherort der Datei:

```markdown
Seit der [Krise 2009](../12-krisen-und-lehren/krise-2009-auftragseinbruch.md) gilt die
Regel, dass kein Kunde mehr als 20 % des Umsatzes ausmachen soll
(siehe [Müller Maschinenbau](../04-kunden/mueller-maschinenbau.md)).
```

Keine Link-Listen im Frontmatter. Der Link steht dort, wo er inhaltlich Sinn ergibt.

## Regel 4: `index.md` und `log.md` sind reserviert

- **`index.md`**: Übersicht eines Ordners. Jeder Ordner hat eines. Das Stamm-`index.md` ist das Dashboard (Firmendaten, Phasenstatus, offene Rückfragen).
- **`log.md`**: Sitzungsprotokoll, nur im Stamm, neuester Eintrag oben.

Beide haben **kein** `type`. Der Linter wertet ein `type` dort als Fehler.

## Regel 5: Nur Markdown

Keine Datenbank, keine Software nötig. Der Ordner kann in git versioniert, auf einem Netzlaufwerk abgelegt oder in Obsidian geöffnet werden.

## Automatisch gepflegte Bereiche

Zwischen diesen Markierungen schreibt `index_generator.py`; dort nichts von Hand ändern:

- `<!-- okf:index:start -->` … `<!-- okf:index:end -->` in jedem Ordner-`index.md`: Tabelle der Themendateien.
- `<!-- ws:offen:start -->` … `<!-- ws:offen:end -->` im Stamm-`index.md`: alle `[NACHFRAGEN: …]` aus dem Ordner, mit Link zur Fundstelle.

## Prüfliste (das prüft der Linter)

- [ ] Jede Themendatei hat Frontmatter mit nicht leerem `type`. (Fehler)
- [ ] `type` stammt aus dem Vokabular. (Warnung)
- [ ] `index.md` und `log.md` haben kein `type`. (Fehler)
- [ ] Relative Links zeigen auf existierende Dateien. (Fehler)
- [ ] Jeder Ordner mit Themendateien hat ein `index.md`. (Warnung)
- [ ] `vertraulichkeit` hat einen gültigen Wert, falls gesetzt. (Warnung)
