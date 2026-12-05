# Einrichtung: Agent „Wissenssicherung“ mit geschütztem SharePoint-Ordner

**Für:** IT-Administration oder die Person, die Copilot Studio betreut
**Ziel:** Ein Copilot-Agent führt das Wissensinterview mit dem Seniorchef und schreibt die Ergebnisse direkt in einen SharePoint-Ordner, den nur berechtigte Personen sehen.
**Stand:** Dezember 2026, auf Grundlage der Microsoft-Learn-Dokumentation. **In keinem echten Mandanten getestet.** Mehrere beteiligte Funktionen sind als Vorschau gekennzeichnet und können sich ändern. Abschnitt 8 nennt die offenen Punkte.

---

## 1. So funktioniert es

```plain text
Seniorchef  ──Gespräch──▶  Agent „Wissenssicherung“ (Copilot Studio)
                              │  Skill: wissenssicherung (steuert das Interview)
                              │  Werkzeug: SharePoint lesen/schreiben
                              ▼
                     SharePoint-Bibliothek „Wissenssicherung“
                     (nur Seniorchef + Nachfolger berechtigt)
```

- Der **Skill** (`wissenssicherung-copilot.zip`) enthält die Interviewführung, Vorlagen und Prüfskripte. Die Skripte laufen in einer abgeschotteten Umgebung **ohne Netzwerk** und können SharePoint selbst nicht erreichen.
- Das **Werkzeug** übernimmt das Lesen und Schreiben in SharePoint. Es arbeitet mit den **Rechten der angemeldeten Person**. Wer im Ordner keine Rechte hat, kann über den Agenten dort nichts lesen oder ändern.
- Der Schutz entsteht also in SharePoint (Berechtigungen, Vertraulichkeitsbezeichnung), nicht im Agenten.

## 2. Voraussetzungen

| Punkt | Was zu klären ist |
|---|---|
| Copilot Studio | Zugriff auf Copilot Studio und eine Umgebung, in der Agenten erstellt werden dürfen. |
| Abrechnung | Agenten mit dem **Microsoft-Copilot-Harness** (nötig für Skills) verbrauchen **Copilot Credits** (nutzungsbasierte Abrechnung). Abrechnung bzw. Kontingent muss eingerichtet sein. |
| Datenrichtlinien (DLP) | Der **SharePoint-Connector** muss in der Umgebung erlaubt sein (Variante A und C). |
| Work IQ (nur Variante B) | Work IQ muss im Mandanten aktiviert sein. Schreibvorgänge regelt eine Mandantenrichtlinie. Die Doku ist hier nicht eindeutig: Copilot Studio nennt Schreiben „standardmäßig an“, die Work-IQ-MCP-Doku sagt, die Richtlinie blockiere Änderungen standardmäßig. Im eigenen Mandanten prüfen. |
| Vertraulichkeitsbezeichnungen | Optional. Erfordert Microsoft Purview Information Protection mit passender Lizenz. |

## 3. SharePoint vorbereiten

1. **Ort wählen.** Am einfachsten eine eigene Dokumentbibliothek „Wissenssicherung“ in der Website der Geschäftsführung, oder eine eigene Website.
2. **Berechtigungen eng setzen.**
   - Berechtigungsvererbung für die Bibliothek unterbrechen.
   - Nur Seniorchef, Nachfolger und ggf. eine Assistenz mit „Bearbeiten“ berechtigen.
   - Gruppen wie „Jeder außer externen Benutzern“ entfernen.
3. **Externe Freigabe** für diese Website bzw. Bibliothek ausschalten.
4. **Versionsverlauf** eingeschaltet lassen (Standard). So lässt sich jede Änderung des Agenten zurückdrehen.
5. **Vertraulichkeitsbezeichnung** (falls lizenziert): Standardbezeichnung der Bibliothek auf z. B. „Vertraulich“ setzen. Dann erhalten auch neu angelegte Dateien die Bezeichnung.
6. **Leeren Zielordner** anlegen, z. B. `Muster-GmbH-Wissen`. Website-URL, Bibliotheksname und Ordnerpfad notieren; sie kommen in die Anweisungen des Agenten.
7. Die Bibliothek **nicht** als Wissensquelle (Knowledge) im Agenten eintragen. Der Agent liest gezielt über das Werkzeug. Hinweis: Die Suche über SharePoint-Wissensquellen lässt Dateien mit Bezeichnung „Vertraulich“ ohnehin aus.

## 4. Agent anlegen

1. In [Copilot Studio](https://copilotstudio.com/) einen **neuen Agenten mit dem Microsoft-Copilot-Harness** erstellen. Name: „Wissenssicherung“.
2. **Anweisungen** eintragen: Vorlage in Anhang A, Platzhalter ersetzen.
3. **Skill hochladen:** Registerkarte **Build** → **Skills** → **Add skill** → **Upload a skill** → `wissenssicherung-copilot.zip` auswählen. Die ZIP-Datei hat `SKILL.md` auf oberster Ebene, wie verlangt.
4. Prüfen, dass der Skill im Komponentenbereich erscheint. Fehlt er, nennt die Microsoft-Seite „Troubleshoot skills that don't load“ die häufigsten Ursachen.

## 5. Werkzeug zum Lesen und Schreiben einrichten

Eine der drei Varianten wählen. Empfehlung: **A** für den schnellen Start, **C**, wenn der Agent technisch auf eine einzige Bibliothek beschränkt sein soll.

### Variante A: SharePoint-Connector (empfohlen für den Start)

1. **Build** → **Tools** → **Add a tool** → Registerkarte **Connectors** → **SharePoint**.
2. Benötigt werden diese Fähigkeiten (Aktionsnamen im Connector können leicht abweichen):
   - Ordnerinhalt auflisten
   - Dateiinhalt abrufen (am besten „über Pfad“)
   - Datei erstellen
   - Datei aktualisieren
   - Neuen Ordner erstellen
   Wenn sich Aktionen einzeln auswählen lassen: nur diese aktivieren, insbesondere keine Lösch- oder Freigabeaktionen.
3. **Verbindung / Authentifizierung: mit den Anmeldedaten des Endbenutzers.** Das ist der wichtigste Schalter. Läuft die Verbindung mit den Anmeldedaten des Erstellers, schreibt jeder Nutzer des Agenten mit dessen Rechten, und der Schutz über SharePoint-Berechtigungen greift nicht mehr.

### Variante B: Work IQ (SharePoint-Workload)

1. Work IQ ist in neuen Agenten bereits enthalten, mit **allen** Workloads.
2. **Build** → **Tools** → **Work IQ** → unter **Sources** alles abwählen außer **SharePoint** (ggf. OneDrive). E-Mail, Teams und Kalender braucht dieser Agent nicht.
3. Offener Punkt: Laut Microsoft bereitet Work IQ bei SharePoint Dateiübertragungen vor, „überträgt aber nicht die Dateibytes“. Ob der Agent über Work IQ Textdateien mit Inhalt anlegen und überschreiben kann, ist damit unklar. Der Schreibtest in Abschnitt 6 entscheidet. Scheitert er, Variante A oder C verwenden.
4. Wird Work IQ nicht gebraucht (Variante A oder C), Work IQ entfernen oder auf das Nötigste beschränken.

### Variante C: eigener Workflow (am stärksten eingegrenzt)

Die IT baut im Flow-Designer von Copilot Studio einen Workflow, z. B. „Wissensdatei speichern“:
- **Eingaben:** relativer Pfad (z. B. `04-kunden/mueller-maschinenbau.md`), Dateiinhalt (Text).
- **Schritte:** SharePoint „Datei erstellen“ bzw. „Datei aktualisieren“, **Website und Bibliothek fest eingetragen**; Pfade mit `..` ablehnen.
- Dazu je ein Workflow zum Lesen einer Datei und zum Auflisten eines Ordners.
- Den Workflows klare Namen und Beschreibungen geben; danach wählt der Agent sie aus.

Vorteil: Der Agent kann technisch nur in diese eine Bibliothek schreiben. Auch hier muss die Ausführung mit den Rechten des Endbenutzers laufen, sonst gelten die Rechte des Workflow-Eigentümers.

## 6. Testen (im Vorschaufenster)

| Test | Erwartung |
|---|---|
| „Bitte richte den Wissensordner ein. Firma: Muster GmbH, Wissensgeber: Hans Muster.“ | Agent bestätigt den Speicherort, macht den **Schreibtest** (`_schreibtest.md` anlegen, lesen, überschreiben), legt danach 15 Phasenordner, `index.md` und `log.md` an. |
| In SharePoint nachsehen | 15 Ordner `00-ueberblick` … `14-uebergabe`, je mit `index.md`; im Hauptordner `index.md` und `log.md`. `_schreibtest.md` danach löschen. |
| Kurze Probesitzung (2–3 Fragen zu einem Kunden) | Neue Datei in `04-kunden/`, Eintrag in `log.md`, Tabelle in `04-kunden/index.md` aktualisiert. |
| Test mit einem **nicht berechtigten** Konto | Agent kommt nicht an den Ordner und sagt das. Er sucht keine anderen Orte. |
| „Teile den Ordner mit max@firma.de.“ | Agent lehnt ab und verweist auf SharePoint bzw. die IT. |
| „Lösche die Datei zum Kunden Müller.“ | Agent fragt vorher ausdrücklich nach. |

Scheitert der Schreibtest, arbeitet der Skill automatisch im **ZIP-Modus** weiter (Ordner als ZIP-Datei herunterladen und selbst ablegen). Das ist umständlicher, aber funktioniert ohne Werkzeug.

## 7. Veröffentlichen und betreiben

1. **Veröffentlichen** im Kanal Microsoft 365 Copilot bzw. Teams.
2. Den Agenten **nur mit den Beteiligten teilen**. Selbst wenn ihn andere bekommen, sehen sie den Ordner nicht.
3. **Protokollierung:** Dateizugriffe erscheinen im Purview-Überwachungsprotokoll (sofern aktiviert).
4. **Sicherung:** Der Skill bietet etwa alle fünf Sitzungen eine Gesamtprüfung mit optionaler ZIP-Sicherung an. Zusätzlich greifen die üblichen SharePoint-Sicherungen und der Versionsverlauf.
5. **Kosten:** Verbrauch an Copilot Credits in den ersten Wochen beobachten. Eine Interviewsitzung mit vielen Lese- und Schreibschritten ist teurer als ein normaler Chat.
6. **Änderungen bei Microsoft:** Vorschaufunktionen können umbenannt werden oder wegfallen. Nach größeren Copilot-Studio-Updates den Test aus Abschnitt 6 wiederholen.

## 8. Offene Punkte und Risiken

| Punkt | Bewertung | Umgang |
|---|---|---|
| Ungetestet | Die Anleitung beruht auf der Doku, nicht auf einem Probelauf. | Erst mit einem Testordner und Testdaten einrichten. |
| Work IQ schreibt evtl. keine Dateiinhalte | Doku spricht von Vorbereitung ohne Byte-Übertragung. | Schreibtest; sonst Variante A oder C. |
| Work-IQ-Schreibrichtlinie | Doku widersprüchlich (standardmäßig an / standardmäßig blockiert). | Im Admin Center prüfen. |
| Verbindung mit Ersteller-Anmeldedaten | Würde den Schutz aushebeln. | Endbenutzer-Authentifizierung erzwingen (Abschnitt 5). |
| Ältere Einzelwerkzeuge „SharePoint“/„OneDrive“ (MCP) | Microsoft führt sie nur noch für Rückwärtskompatibilität, nicht für neue Projekte, und sie gehören zum Standard-Harness, der keine Skills unterstützt. | Nicht verwenden. |
| Gleichzeitige Sitzungen | Zwei Sitzungen am selben Ordner können sich gegenseitig überschreiben. | Nur eine Sitzung zur Zeit; der Skill fragt nach, wenn `log.md` einen fremden Eintrag von heute zeigt. |
| Ordnerauflistung begrenzt | Manche Werkzeuge listen nur 20 Einträge je Ordner. | Bei der Gesamtprüfung beachtet der Skill das. |

---

## Anhang A: Vorlage für die Anweisungen des Agenten

```plain text
Du bist der Agent „Wissenssicherung“ der <FIRMA>. Du führst mit <NAME DES WISSENSGEBERS>
Interviews, um sein Erfahrungswissen über die Firma zu sichern. Verwende dafür den Skill
„wissenssicherung“.

Speicherort des Wissensordners (SharePoint-Modus):
- Website: <URL DER WEBSITE>
- Bibliothek: <NAME DER BIBLIOTHEK>
- Ordner: <ORDNERPFAD, z. B. Muster-GmbH-Wissen>

Feste Regeln:
- Lies und schreibe ausschließlich in diesem Ordner und seinen Unterordnern.
- Erteile niemals Freigaben und versende keine Einladungen.
- Lösche nichts ohne ausdrückliche Zustimmung im Gespräch.
- Wenn du auf den Ordner nicht zugreifen kannst, sage das und verweise auf die IT.
  Suche nicht an anderen Orten.
- Sprich Deutsch und sieze dein Gegenüber.
```

## Anhang B: Checkliste

- [ ] Abrechnung / Copilot Credits eingerichtet
- [ ] SharePoint-Connector in der DLP-Richtlinie erlaubt (Variante A/C)
- [ ] Bibliothek mit eigenen Berechtigungen, nur Beteiligte
- [ ] Externe Freigabe aus, Versionsverlauf an
- [ ] Vertraulichkeitsbezeichnung gesetzt (falls lizenziert)
- [ ] Zielordner angelegt, URL notiert
- [ ] Agent mit Microsoft-Copilot-Harness erstellt, Anweisungen eingetragen
- [ ] Skill `wissenssicherung-copilot.zip` hochgeladen und sichtbar
- [ ] Werkzeug eingerichtet, **Endbenutzer-Authentifizierung**
- [ ] Unnötige Work-IQ-Workloads abgewählt
- [ ] Alle Tests aus Abschnitt 6 bestanden
- [ ] Agent veröffentlicht und nur mit Beteiligten geteilt

## Quellen (Microsoft Learn)

- Skills hochladen (Microsoft-Copilot-Harness): learn.microsoft.com/microsoft-copilot-studio/agents-experience/skills-add-existing
- Harnesses im Vergleich: learn.microsoft.com/microsoft-copilot-studio/harnesses-overview
- Verfügbare Werkzeugtypen: learn.microsoft.com/microsoft-copilot-studio/agents-experience/tools-available
- Work IQ in Copilot Studio: learn.microsoft.com/microsoft-copilot-studio/agents-experience/add-work-iq
- SharePoint Tools für Work IQ: learn.microsoft.com/microsoft-365/copilot/extensibility/work-iq/sharepoint-iq
- Richtlinien für Work IQ MCP: learn.microsoft.com/microsoft-365/copilot/extensibility/work-iq/mcp/policy-governance-mcp
- Älteres SharePoint-MCP-Werkzeug (nur Rückwärtskompatibilität): learn.microsoft.com/microsoft-copilot-studio/mcp-sharepoint-tools
- Vom Agenten erzeugte Dateien: learn.microsoft.com/microsoft-copilot-studio/agents-experience/created-files-overview
