# Phasen-Playbook

Der Gesprächsleitfaden. Die Reihenfolge ist ein Vorschlag; der Wissensgeber darf springen. Je Phase: Ziel ankündigen, Leitfragen stellen (3–5 pro Block, nummeriert), nachfragen, zusammenfassen, bestätigen lassen, schreiben, Stamm-`index.md` und `log.md` aktualisieren. Den `type` jeder Datei regelt [`typ_vokabular.md`](typ_vokabular.md). Nachfragetechniken: [`interviewtechnik.md`](interviewtechnik.md).

Die Leitfragen sind Einstiege, keine Checkliste. Wer eine gute Geschichte erzählt, beantwortet oft drei Fragen auf einmal.

**Richtwert:** Phase 0 bis 2 in der ersten Sitzung, danach ein bis zwei Phasen pro Sitzung. Kunden (4) und Personal (10) brauchen oft je eine eigene Sitzung.

---

## PHASE 0 — Auftakt (`00-ueberblick`)
**Ziel:** Person, Anlass und Firma in groben Zügen verstehen, bevor ins Detail gegangen wird.
**Leitfragen:**
1. Erzählen Sie mir in Ihren Worten, was Ihre Firma macht und für wen.
2. Seit wann sind Sie dabei, und welche Rollen hatten Sie über die Jahre?
3. Warum wollen Sie Ihr Wissen jetzt festhalten (Nachfolge, Ruhestand, Absicherung, Entlastung)? Wer soll den Ordner später nutzen?
4. Eckdaten: Rechtsform, Gesellschafter, Standorte, Mitarbeiterzahl, ungefährer Umsatz.
5. Welche Begriffe oder Abkürzungen benutzt man bei Ihnen im Haus, die ein Neuer nicht versteht?
**Erzeugt:** `firmenprofil.md` (Firmenprofil), `wissensgeber.md` (Personenprofil des Interviewten, Anlass, künftige Leser), `glossar.md` (Glossar). Dazu das Stamm-`index.md` (Firmendaten ausfüllen) und den ersten `log.md`-Eintrag.

## PHASE 1 — Firmengeschichte (`01-geschichte`)
**Ziel:** die Geschichte so erzählen lassen, dass das Warum hinter heutigen Strukturen sichtbar wird.
**Leitfragen:**
1. Wie hat alles angefangen? Wer hat gegründet, mit welcher Idee, unter welchen Umständen?
2. Was waren die drei, vier Wendepunkte, ohne die die Firma heute anders aussähe?
3. Gibt es etwas in der Firma, das Außenstehende seltsam finden, das aber einen guten Grund hat? (Standort, Sortiment, eine bestimmte Regel, ein alter Lieferant)
4. Welche Entscheidungen von damals wirken bis heute?
5. Worauf sind Sie im Rückblick am meisten stolz?
**Erzeugt:** `chronik.md` (Chronik, Zeitleiste mit Jahreszahlen), je Wendepunkt eine Datei `wendepunkt-<jahr>-<stichwort>.md` (Hintergrund), `warum-so.md` (Hintergrund: Sammlung „Warum ist das so?“).

## PHASE 2 — Werte und ungeschriebene Regeln (`02-werte-und-regeln`)
**Ziel:** die gelebte Haltung und die Regeln festhalten, die jeder Alteingesessene kennt, aber nirgends stehen.
**Leitfragen:**
1. Wann haben Sie einen Auftrag oder Kunden abgelehnt? Warum?
2. Was darf man bei Ihnen auf keinen Fall tun? Wofür gab es schon mal richtig Ärger?
3. Was erwarten Sie von einem guten Mitarbeiter, ohne dass es im Arbeitsvertrag steht?
4. Welche Gepflogenheiten gibt es (Handschlag, Weihnachtsgeschenke, wie man mit Reklamationen umgeht, Zahlungsmoral)?
5. Was soll auf keinen Fall verloren gehen, wenn Sie nicht mehr da sind?
**Erzeugt:** `haltung.md` (Werte), `ungeschriebene-regeln.md` (Regel, nummerierte Liste mit Begründung und Beispiel je Regel), bei Bedarf `tabus.md` (Regel).

## PHASE 3 — Strategie und Markt (`03-strategie-und-markt`)
**Ziel:** verstehen, womit die Firma ihr Geld verdient, wo sie im Markt steht und wohin es gehen sollte.
**Leitfragen:**
1. Womit verdienen Sie wirklich Geld? Welche Leistungen tragen die Firma, welche laufen nur mit?
2. Warum kommen Kunden zu Ihnen und nicht zur Konkurrenz?
3. Wer sind Ihre ernsthaften Wettbewerber? Was wissen Sie über sie, das nicht auf deren Website steht?
4. Welche Veränderungen im Markt sehen Sie kommen (Kunden, Technik, Fachkräfte, Regulierung)?
5. Wenn Sie zehn Jahre jünger wären, was würden Sie strategisch anders machen?
**Erzeugt:** `geschaeftsmodell.md` (Geschäftsmodell), `marktposition.md` (Marktwissen), `wettbewerber/<name>.md` je relevantem Wettbewerber (Wettbewerber), `ausblick.md` (Strategie: Chancen, Gefahren, Empfehlungen des Wissensgebers).

## PHASE 4 — Schlüsselkunden (`04-kunden`)
**Ziel:** für jeden wichtigen Kunden die Beziehung, ihre Geschichte und die Fallstricke festhalten.
**Vorab:** Liste der 5–15 wichtigsten Kunden erfragen (nach Umsatz und nach strategischer Bedeutung). Dann Kunde für Kunde.
**Leitfragen je Kunde:**
1. Seit wann, wie kam die Verbindung zustande, wer sind die Ansprechpartner?
2. Was ist diesem Kunden wichtig, worauf reagiert er empfindlich?
3. Welche Absprachen, Sonderkonditionen oder Zusagen gibt es, auch mündliche?
4. Gab es Krisen oder Konflikte mit ihm? Wie wurden sie gelöst?
5. Was muss ein Nachfolger beim ersten Besuch wissen?
**Erzeugt:** `<kundenname>.md` je Kunde (Kundenprofil), `kundenpflege.md` (Leitfaden: wie man bei Ihnen mit Kunden umgeht, Reklamationen, Preisverhandlungen).

## PHASE 5 — Lieferanten und Partner (`05-lieferanten-und-partner`)
**Ziel:** kritische Lieferanten, Subunternehmer und Kooperationen samt Beziehungsgeschichte sichern.
**Leitfragen:**
1. Ohne welche Lieferanten stünde der Betrieb still? Gibt es Alternativen?
2. Wo haben Sie besondere Konditionen oder eine besondere Beziehung, und worauf beruht sie?
3. Mit welchen Partnern arbeiten Sie zusammen (Subunternehmer, Arbeitsgemeinschaften, Handelsvertreter)?
4. Mit wem gab es schlechte Erfahrungen, und mit wem sollte man nie wieder arbeiten?
**Erzeugt:** `<name>.md` je Lieferant oder Partner (Partnerprofil), `einkauf-grundsaetze.md` (Leitfaden).

## PHASE 6 — Netzwerk (`06-netzwerk`)
**Ziel:** die Beziehungen außerhalb des Tagesgeschäfts sichern, die oft nur am Chef hängen.
**Leitfragen:**
1. Hausbank und weitere Banken: Wer ist Ihr Ansprechpartner, wie ist das Verhältnis, was sollte ein Nachfolger wissen?
2. Steuerberater, Anwalt, Wirtschaftsprüfer, Versicherungsmakler: wer, seit wann, wofür?
3. Behörden, Kammer, Innung, Verbände, Politik vor Ort: Wen kennen Sie, wer hat schon mal geholfen?
4. Gibt es Personen, die man anrufen kann, wenn es brennt?
5. Welche Kontakte sind persönlich und würden mit Ihnen gehen, wenn man sie nicht aktiv übergibt?
**Erzeugt:** `hausbank.md` und weitere `<organisation>.md` (Kontakt), `berater.md` (Kontakt, Übersicht), `notfallkontakte.md` (Kontakt). Bei Personen nur geschäftlich Relevantes festhalten.

## PHASE 7 — Leistungen und Kalkulation (`07-leistungen-und-kalkulation`)
**Ziel:** Produkt- und Leistungswissen sowie die Kunst der Preisfindung sichern.
**Leitfragen:**
1. Welche Produkte oder Leistungen bieten Sie an, und welche Besonderheiten muss man kennen?
2. Wie kalkulieren Sie ein Angebot? Welche Faustregeln, Zuschläge, Erfahrungswerte nutzen Sie?
3. Woran erkennen Sie, dass ein Auftrag Geld verlieren wird, bevor Sie ihn annehmen?
4. Wo weichen Sie bewusst von der Kalkulation ab, und warum?
5. Welche Leistungen würden Sie heute nicht mehr anbieten?
**Erzeugt:** `<leistung>.md` je Leistungsbereich (Leistung), `kalkulation-faustregeln.md` (Kalkulationswissen), `angebots-warnsignale.md` (Kalkulationswissen).

## PHASE 8 — Abläufe (`08-ablaeufe`)
**Ziel:** die Abläufe festhalten, die nicht schiefgehen dürfen, und die Handgriffe, die nur Erfahrene kennen.
**Leitfragen:**
1. Welche drei bis fünf Abläufe dürfen auf keinen Fall ausfallen (Auftragsabwicklung, Fertigung, Abrechnung, Wartung)?
2. Was machen Sie dabei persönlich, das sonst niemand macht?
3. Welche Tricks, Prüfschritte oder Erfahrungswerte verhindern Fehler?
4. Welche Werkzeuge, Programme und Zugänge braucht man? Wo liegt was? (Keine Passwörter aufschreiben, nur wo sie hinterlegt sind.)
5. Was passiert im Notfall (Maschinenausfall, Brand, IT-Ausfall, Ausfall einer Schlüsselperson)?
**Erzeugt:** `prozess-<name>.md` je kritischem Ablauf (Prozess), `arbeitsanweisung-<name>.md` für konkrete Handgriffe (Arbeitsanweisung), `werkzeuge-und-systeme.md` (Leitfaden), `notfallplan.md` (Leitfaden).

## PHASE 9 — Finanzen (`09-finanzen`)
**Ziel:** verstehen, wie die Firma finanziell tickt und worauf man achten muss.
**Leitfragen:**
1. Welche Zahlen schauen Sie sich regelmäßig an, und woran merken Sie früh, dass etwas schiefläuft?
2. Wie ist die Firma finanziert (Eigenkapital, Kredite, Leasing, Bürgschaften)? Gibt es persönliche Haftungen?
3. Wie sieht das Jahr finanziell aus (Saison, Liquiditätsengpässe, große Zahlungstermine)?
4. Welche finanziellen Risiken oder Altlasten sollte ein Nachfolger kennen?
5. Wie trennen Sie Firmen- und Privatvermögen (Betriebsimmobilie, Darlehen der Gesellschafter)?
**Erzeugt:** `kennzahlen.md` (Kennzahl, mit Schwellen und Bedeutung), `finanzierung.md` (Finanzwissen), `jahresverlauf.md` (Finanzwissen), `finanzielle-risiken.md` (Finanzwissen). Konkrete Beträge nur, wenn der Wissensgeber es wünscht; Vertraulichkeit setzen.

## PHASE 10 — Personal und Führung (`10-personal`)
**Ziel:** Organisation, Schlüsselpersonen und den Führungsstil festhalten.
**Leitfragen:**
1. Wie ist die Firma organisiert, wer entscheidet was (auch abweichend vom Organigramm)?
2. Wer sind die Schlüsselpersonen, und welches Wissen hängt an ihnen? Wer geht bald in Rente?
3. Wie führen Sie? Was hat sich bewährt, was nicht?
4. Wie gewinnen und halten Sie gute Leute? Wie läuft es mit Betriebsrat, Ausbildung, Nachwuchs?
5. Gibt es Konflikte oder Empfindlichkeiten, die ein Nachfolger kennen sollte?
**Erzeugt:** `organisation.md` (Organisation), `<vorname-nachname>.md` je Schlüsselperson (Personenprofil, `vertraulichkeit: vertraulich`), `fuehrung.md` (Leitfaden). Vor dem Festhalten persönlicher Einschätzungen nachfragen.

## PHASE 11 — Entscheidungsmuster (`11-entscheidungen`)
**Ziel:** die Denkweise des Wissensgebers so beschreiben, dass andere ähnlich gut entscheiden können.
**Leitfragen:**
1. Welche Entscheidungen treffen Sie immer selbst? Nach welchen Kriterien?
2. Erzählen Sie von einer schwierigen Entscheidung: Was lag auf dem Tisch, was gab den Ausschlag?
3. Wann sagen Sie grundsätzlich Nein (Kunden, Investitionen, Personal, Preise)?
4. Woran merken Sie, dass ein Bauchgefühl richtig ist?
5. Wenn Ihr Nachfolger vor Fall X steht (konkretes Szenario vorschlagen), was würden Sie ihm raten?
**Erzeugt:** `entscheidungsmuster-<bereich>.md` (Entscheidungsmuster: Kriterien, Gewichtung, typische Fragen), `fall-<stichwort>.md` je erzählter Entscheidung (Fallbeispiel: Lage, Optionen, Entscheidung, Ergebnis, Lehre).

## PHASE 12 — Krisen und Lehren (`12-krisen-und-lehren`)
**Ziel:** aus Fehlern und schweren Zeiten lernen, ohne sie wiederholen zu müssen.
**Leitfragen:**
1. Was war die schwerste Zeit für die Firma? Wie sind Sie durchgekommen?
2. Welcher Fehler hat am meisten gekostet, und was haben Sie daraus geändert?
3. Welche Warnsignale hätte man früher sehen können?
4. Gibt es Risiken, die Sie heute für unterschätzt halten?
**Erzeugt:** `krise-<jahr>-<stichwort>.md` je Ereignis (Fallbeispiel), `lehren.md` (Lehre: verdichtete Erkenntnisse, jede mit Link auf ihren Fall).

## PHASE 13 — Recht und Pflichten (`13-recht-und-pflichten`)
**Ziel:** wissen, welche Verträge, Genehmigungen, Fristen und Verpflichtungen bestehen und wo die Unterlagen liegen.
**Leitfragen:**
1. Welche Verträge sind wichtig (Gesellschaftsvertrag, Miet- und Pachtverträge, Rahmenverträge, Lizenzen)? Wo liegen sie?
2. Welche Genehmigungen, Zulassungen, Zertifikate braucht der Betrieb, und wann laufen sie ab?
3. Gibt es laufende oder drohende Streitigkeiten, Gewährleistungsfälle, Altlasten?
4. Welche Zusagen gibt es, die nicht schriftlich festgehalten sind?
5. Was ist für die Nachfolge rechtlich geregelt, was noch offen (Testament, Gesellschaftsanteile, Vollmachten)?
**Erzeugt:** `vertraege.md` (Rechtsdokument: Übersicht mit Ablageort), `genehmigungen.md` (Rechtsdokument), `fristen.md` (Frist: Datum, Inhalt, Verantwortlicher), `muendliche-zusagen.md` (Rechtsdokument). Keine Rechtsberatung geben; offene Fragen als `[NACHFRAGEN: Anwalt/Steuerberater]` markieren.

## PHASE 14 — Übergabe (`14-uebergabe`)
**Ziel:** zusammenführen, was noch fehlt, und die Übergabe planen.
**Leitfragen:**
1. Was haben wir noch nicht besprochen, das Ihnen wichtig ist?
2. Welche Aufgaben und Beziehungen müssen persönlich übergeben werden, und an wen?
3. In welcher Reihenfolge und bis wann sollte das passieren?
4. Welche Rolle möchten Sie nach der Übergabe noch haben?
5. Was wünschen Sie sich für die Zukunft der Firma?
**Erzeugt:** `uebergabeplan.md` (Übergabeplan: Aufgabe/Beziehung, Empfänger, Termin, Status), `offene-punkte.md` (Offener Punkt), `vermaechtnis.md` (Werte: persönliche Botschaft des Wissensgebers an die Nachfolger, möglichst in seinen Worten).

---

## Stamm-`index.md` als Dashboard

Das Gerüst legt eine Tabelle mit allen Phasen an. Nach jeder Phase den Status setzen:

| Phase | Bereich | Status | Sitzung |
|---|---|---|---|
| 0 | Auftakt | ✅ | 1 (2026-12-04) |
| 1 | Firmengeschichte | 🚧 | 1 |
| 2 | Werte und Regeln | ⬜ | |

Legende: ✅ erledigt · 🚧 begonnen · ⬜ offen. Darunter die Zeile **Vorschlag für die nächste Sitzung:** … und den automatisch erzeugten Block „Offene Rückfragen“ (vom Index-Generator).

## `log.md`-Einträge

Pro Sitzung ein Eintrag, neuester oben:

```markdown
## 2026-12-04T14:00:00Z — Sitzung 1: Auftakt und Firmengeschichte

- **Teilnehmer:** Hans Muster (Wissensgeber), Lisa Muster (Nachfolgerin, Protokoll)
- **Bearbeitet:** Phase 0 vollständig, Phase 1 begonnen
- **Neue Dateien:** 00-ueberblick/firmenprofil.md, 01-geschichte/chronik.md, …
- **Wichtige Aussagen:** …
- **Offen für nächstes Mal:** Wendepunkt 1998 vertiefen, Glossar ergänzen
```
