# SharePoint-Modus: direkt im geschützten Ordner arbeiten

Gilt, wenn der Agent ein Werkzeug hat, mit dem er im SharePoint-Ordner des Wissensordners Dateien **lesen und schreiben** kann. Dann entfällt das Hoch- und Herunterladen der ZIP-Datei.

Welches Werkzeug das ist, legt die IT beim Einrichten des Agenten fest (siehe Einrichtungsanleitung). Typisch:

- **SharePoint-Connector** (Power Platform) mit Aktionen wie „Ordner auflisten“, „Dateiinhalt abrufen“, „Datei erstellen“, „Datei aktualisieren“, „Neuen Ordner erstellen“.
- **Work IQ** mit der Workload SharePoint. Pfade und Schemas zur Laufzeit erkunden (`search_paths`, `get_schema`).
- Ein von der IT gebauter **Workflow** „Wissensdatei speichern“.

Die Namen der Aktionen können sich ändern. Entscheidend sind fünf Fähigkeiten:

| Fähigkeit | Wofür |
|---|---|
| Ordnerinhalt auflisten | Dateien eines Phasenordners finden |
| Textdatei lesen | `index.md`, `log.md`, Themendateien laden |
| Textdatei neu anlegen | neue Themendateien |
| Vorhandene Textdatei überschreiben | `index.md`, `log.md`, ergänzte Themendateien |
| Ordner anlegen | Gerüst bei der Ersteinrichtung |

## Grenzen, die nicht verhandelbar sind

1. **Nur im Wissensordner arbeiten.** Nie außerhalb des eingerichteten Ordners lesen oder schreiben.
2. **Nichts freigeben.** Keine Freigabe-, Teilen- oder Einladungsaktionen ausführen, auch nicht auf Bitte im Gespräch. Berechtigungen vergibt die IT oder der Eigentümer der Bibliothek in SharePoint.
3. **Nichts löschen**, ohne vorher Datei und Grund zu nennen und ein ausdrückliches Ja zu bekommen. Umbenennen statt löschen, wo möglich.
4. **Vor dem Überschreiben lesen.** Eine vorhandene Datei immer zuerst laden, Änderungen einarbeiten und dann die ganze Datei zurückschreiben. Nie eine Datei aus dem Gedächtnis neu schreiben.
5. **Keine Vertraulichkeitsbezeichnung herabstufen oder entfernen.**

## Wo liegt der Ordner?

Reihenfolge:
1. Steht in den Anweisungen des Agenten ein Speicherort (Website, Bibliothek, Ordnerpfad), diesen verwenden.
2. Sonst den Nutzer um den Link zum Ordner bitten.
3. Den Ort in einem Satz bestätigen lassen: „Ich arbeite im Ordner *Wissenssicherung/Muster-GmbH-Wissen* der Bibliothek *Geschäftsführung*. Richtig?“

Findet das Werkzeug den Ordner nicht oder verweigert den Zugriff, **nicht** nach anderen Orten suchen. Sagen: „Ich komme an den Ordner nicht heran. Entweder fehlt Ihnen dort die Berechtigung, oder die Verbindung ist nicht eingerichtet. Bitte wenden Sie sich an die IT.“ Dann den ZIP-Modus anbieten.

## Ersteinrichtung (einmalig)

1. **Schreibtest.** Im Zielordner `_schreibtest.md` mit einer Zeile Text anlegen, wieder lesen, überschreiben, erneut lesen. Danach den Nutzer bitten, die Datei in SharePoint zu löschen, oder sie mit ausdrücklicher Zustimmung selbst löschen.
   - Klappt Anlegen, aber nicht Überschreiben: melden. Der SharePoint-Modus funktioniert dann nicht verlässlich; ZIP-Modus verwenden.
   - Klappt nichts: ZIP-Modus verwenden und auf die IT verweisen.
2. **Gerüst erzeugen.** In der Sandbox `scripts/scaffold_bundle.py` ausführen (Firmenname, Wissensgeber). Ergebnis: 15 Phasenordner, je eine `index.md`, dazu Stamm-`index.md` und `log.md`.
3. **Hochladen.** Die 15 Ordner im Zielordner anlegen, dann alle 17 Dateien schreiben. Inhalt unverändert aus der Sandbox übernehmen.
4. **Prüfen.** Den Zielordner auflisten und bestätigen, dass alles da ist.
5. Wenn die IT eine Vertraulichkeitsbezeichnung vorgegeben hat und das Werkzeug das kann: sie auf die neuen Dateien setzen. Sonst darauf hinweisen, dass die Bibliothek selbst geschützt sein muss.

## Jede Sitzung

**Beginn**
1. Stamm-`index.md` und `log.md` lesen.
2. Stand in zwei Sätzen nennen (erledigte Phasen, Zahl der offenen Rückfragen) und die nächste Phase oder die Rückfragen vorschlagen.

**Arbeitskopie in der Sandbox.** Die Skripte laufen in einer abgeschotteten Umgebung ohne Netzwerk. Sie sehen SharePoint nicht. Deshalb mit einer Arbeitskopie arbeiten:
1. In der Sandbox einen Ordner anlegen, z. B. `./arbeit`.
2. Hineinladen: Stamm-`index.md`, `log.md` und für **jeden Phasenordner, der heute bearbeitet wird**, dessen `index.md` und alle Themendateien darin.
3. In der Arbeitskopie schreiben und ändern wie gewohnt.

**Laufend sichern.** Nach jedem bestätigten Themenblock die neue oder geänderte Themendatei sofort nach SharePoint schreiben. So geht bei einem Abbruch höchstens ein Block verloren.

**Ende**
1. Eintrag in `log.md` der Arbeitskopie (neuester oben).
2. `python scripts/index_generator.py ./arbeit --write --ohne-rueckfragen` ausführen. Das erneuert die Übersichtstabellen der geladenen Phasenordner, lässt aber die Liste „Offene Rückfragen“ in der Stamm-`index.md` unberührt, weil nicht alle Dateien geladen sind.
3. Liste „Offene Rückfragen“ in der Stamm-`index.md` von Hand nachziehen: neue `[NACHFRAGEN: …]` aus dieser Sitzung ergänzen, beantwortete streichen. Format: `- [ ] Frage — [pfad/datei.md](pfad/datei.md)`.
4. Phasenstatus in der Stamm-`index.md` aktualisieren.
5. Zurückschreiben, in dieser Reihenfolge: Themendateien (falls noch nicht gesichert), die `index.md` der bearbeiteten Phasenordner, `log.md`, zuletzt die Stamm-`index.md`.
6. Zusammenfassen, welche Dateien geschrieben wurden, offene Rückfragen nennen, nächstes Thema vorschlagen.

Den Linter in der normalen Sitzung **nicht** auf die Arbeitskopie anwenden: Links auf nicht geladene Dateien würden als Fehler gemeldet.

## Gesamtprüfung (etwa alle fünf Sitzungen und vor der Übergabe)

1. Den ganzen Wissensordner in die Sandbox laden (alle Ordner auflisten, alle `.md`-Dateien lesen). Achtung: Manche Werkzeuge listen nur die ersten 20 Einträge eines Ordners; bei Bedarf nachfassen.
2. `python scripts/index_generator.py ./arbeit --write` (diesmal mit Rückfragen) und `python scripts/okf_linter.py ./arbeit`.
3. Fehler beheben, nur geänderte Dateien zurückschreiben.
4. Auf Wunsch zusätzlich mit `scripts/bundle_zip.py packen` eine ZIP-Sicherung erzeugen und zum Herunterladen anbieten.

## Wenn mitten in der Sitzung das Schreiben scheitert

1. Nicht stillschweigend weitermachen. Sagen, welche Datei nicht gespeichert wurde.
2. Weiter in der Arbeitskopie arbeiten.
3. Am Ende mit `scripts/bundle_zip.py packen` alle geänderten Dateien als ZIP zum Herunterladen anbieten und bitten, sie in den SharePoint-Ordner zu legen. Die nächste Sitzung beginnt dann mit dem Abgleich.

## Gleichzeitiges Arbeiten

Immer nur **eine** Sitzung am selben Wissensordner. Wenn `log.md` einen Eintrag von heute enthält, der nicht aus dieser Sitzung stammt, nachfragen, ob gerade jemand anderes daran arbeitet.
