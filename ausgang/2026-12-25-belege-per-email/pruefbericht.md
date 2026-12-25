# Prüfbericht: Belege per E-Mail weiterleiten

Quelle: `eingang/release-beispiel.md`. Zählbares prüft `pruefung/check.py`, den Rest hat Claude bewertet. **Kein Text ist freigegeben.** Die Freigabe macht ein Mensch.

## Was nach dem ersten Check geändert wurde

Die Skills sehen vor, dass Claude Entwürfe nach dem Check nicht selbst überarbeitet. Für diesen Durchgang war das Beheben der Befunde ausdrücklich Teil der Aufgabe. Damit es nachvollziehbar bleibt, stehen hier alle Änderungen.

| Datei | Befund | Geprüft von | Änderung |
| --- | --- | --- | --- |
| blogartikel.md | V1 Länge, 725 statt mindestens 800 Wörter | Skript | Abschnitt „Lohnt sich das auch, wenn ich nur wenige Belege habe?“ ergänzt |
| changelog.md | T2 Satzlänge, ein Satz mit 27 Wörtern | Skript | in zwei Sätze geteilt, weiterhin eine Zeile |
| blogartikel.md | T6, zwei Aussagen stehen nicht im Input | KI | mit `[ANNAHME PRÜFEN]` markiert |
| blogartikel.md | T6, Foto einer Quittung klang wie eine zugesagte Funktion | KI | neutral formuliert |
| blogartikel.md | T6, Bestellbestätigung ist nicht unbedingt ein Beleg | KI | Beispiel ersetzt |
| blogartikel.md | Schluss enthielt zwei Aufforderungen | KI | auf eine gekürzt |

## blogartikel.md

| Regel | Geprüft von | Ergebnis | Fundstelle | Vorschlag |
| --- | --- | --- | --- | --- |
| T1 Nutzen zuerst | KI | erfüllt | „Rechnungen, die per Mail kommen, musst du nicht mehr von Hand in Nordlicht hochladen.“ | keiner |
| T2 Satzlänge | Skript | erfüllt | Ø 10,6 Wörter, längster Satz 18 | keiner |
| T3 Fachbegriffe | KI | erfüllt | Belege, Banktransaktion, Lieferant, Umsatz und Weiterleitungsregel sind im Text erklärt | keiner |
| T5 No-Gos | Skript | erfüllt | keine | keiner |
| T6 Belegte Aussagen | KI | erfüllt, mit Markierungen | „erst später bezahlst [ANNAHME PRÜFEN]“, „auf ein Wort im Betreff achten [ANNAHME PRÜFEN]“ | bestätigen oder streichen |
| T7 Du-Form | Skript | erfüllt | durchgehend Du | keiner |
| T8 Titel | Skript | erfüllt | 55 Zeichen | keiner |
| T8 Meta-Description | Skript | erfüllt | 152 Zeichen | keiner |
| V1 Länge | Skript | erfüllt | 848 Wörter | keiner |
| G1 Kurze Antwort, Länge | Skript | erfüllt | 45 Wörter | keiner |
| G1 Kurze Antwort, allein verständlich | KI | erfüllt | erklärt Nordlicht und Banktransaktion im Absatz selbst | keiner |
| G2 Fragen | Skript | erfüllt | 5 Fragen | keiner |
| G3 FAQ und Schema | Skript | erfüllt | 5 Fragen, Schema gültig | keiner |
| Gedankenstriche | Skript | erfüllt | keine | keiner |
| Ton und feste Begriffe | KI | erfüllt | „Eine Sache geht noch nicht.“ | keiner |

## linkedin-post.md

| Regel | Geprüft von | Ergebnis | Fundstelle | Vorschlag |
| --- | --- | --- | --- | --- |
| T1 Nutzen zuerst | KI | nicht erfüllt (A und B) | A beginnt mit „Wie viele Rechnungen liegen gerade in deinem Postfach“, B mit „Eine Rechnung weiterleiten kann jeder.“ | Regelkonflikt: Die Vorlage verlangt eine Beobachtung oder Frage als Einstieg, der Nutzen folgt darum später. Vorschlag: T1 für LinkedIn lockern statt den Text ändern |
| T2 Satzlänge | Skript | erfüllt | Ø 9,5 Wörter, längster Satz 18 | keiner |
| T4 Eine Handlungsaufforderung | KI | erfüllt | A „Lies nach, wie es funktioniert.“, B „Schau dir an, wie es funktioniert.“ | keiner |
| T5 No-Gos | Skript | erfüllt | keine | keiner |
| T6 Belegte Aussagen | KI | erfüllt, mit Platzhalter | B, `[PERSÖNLICHES ERLEBNIS DER GRÜNDERIN FEHLT …]` | Erlebnis von der Gründerin einholen. Auch die Ich-Aussagen in B sind ein Vorschlag, den sie bestätigen muss |
| T7 Du-Form | Skript | erfüllt | durchgehend Du | keiner |
| T9 Erste Zeile | Skript | erfüllt | A 104, B 81 Zeichen | keiner |
| V1 Länge | Skript | erfüllt | A 846, B 793 Zeichen | B nach dem Ausfüllen erneut prüfen |
| V2 Hashtags | Skript | erfüllt | je 3 | keiner |
| Gedankenstriche | Skript | erfüllt | keine | keiner |
| Ton und feste Begriffe | KI | erfüllt | „kleinen GmbHs und UGs“ | keiner |

## kunden-email.md

| Regel | Geprüft von | Ergebnis | Fundstelle | Vorschlag |
| --- | --- | --- | --- | --- |
| T1 Nutzen zuerst | KI | erfüllt | „Rechnungen aus deinem Postfach musst du nicht mehr von Hand hochladen.“ | keiner |
| T2 Satzlänge | Skript | erfüllt | Ø 8,4 Wörter, längster Satz 15 | keiner |
| T3 Fachbegriffe | KI | erfüllt | Banktransaktion und Weiterleitungsregel sind erklärt | keiner |
| T4 Eine Handlungsaufforderung | KI | erfüllt | Button „Adresse ansehen“ | keiner |
| T5 No-Gos | Skript | erfüllt | keine | keiner |
| T6 Belegte Aussagen | KI | erfüllt | alle Funktionen stehen im Input | keiner |
| T7 Du-Form | Skript | erfüllt | durchgehend Du | keiner |
| T10 Betreff | Skript | erfüllt | 43 Zeichen | keiner |
| V1 Länge | Skript | erfüllt | 135 Wörter | keiner |
| V2 Vorschautext | Skript | erfüllt | 61 Zeichen | keiner |
| V3 Standard-Abschluss | Skript | erfüllt | vorhanden | keiner |
| Gedankenstriche | Skript | erfüllt | keine | keiner |
| Ton und feste Begriffe | KI | erfüllt | sagt auch, was noch nicht geht | keiner |

## changelog.md

| Regel | Geprüft von | Ergebnis | Fundstelle | Vorschlag |
| --- | --- | --- | --- | --- |
| T1 Nutzen zuerst | KI | erfüllt | „Leite Belege als PDF, JPG oder PNG an deine Nordlicht-Adresse weiter.“ | keiner |
| T2 Satzlänge | Skript | erfüllt | Ø 14,5 Wörter, längster Satz 18 | keiner |
| T5 No-Gos | Skript | erfüllt | keine | keiner |
| T6 Belegte Aussagen | KI | erfüllt | alles steht im Input | keiner |
| T7 Du-Form | Skript | erfüllt | durchgehend Du | keiner |
| V1 Eine Zeile | Skript | erfüllt | 1 Zeile | keiner |
| Gedankenstriche | Skript | erfüllt | keine | keiner |
| Ton und feste Begriffe | KI | erfüllt | sachlich | keiner |

## Offene Platzhalter

- `[STARTDATUM FEHLT]` in allen vier Texten. Der Input sagt nur „ab nächster Woche“.
- `[FUNDORT DER ADRESSE FEHLT]` in Blog und E-Mail. Wo sehen Kundinnen und Kunden ihre Adresse?
- `[PERSÖNLICHES ERLEBNIS DER GRÜNDERIN FEHLT …]` in LinkedIn Variante B
- `[ANNAHME PRÜFEN]` zweimal im Blog
- `[LINK: Ratgeber Belege organisieren]` und `[LINK: Registrierung]` im Blog

Stellen mit `[FACHLICH PRÜFEN]`: keine. Die Texte enthalten keine Aussagen zu Steuern, Fristen oder Recht.

## Fragen ans Produktteam

- Manche Mailprogramme schicken beim Einrichten einer automatischen Weiterleitung einen Bestätigungscode an die Zieladresse. Wie kommen Kundinnen und Kunden an diesen Code? Ohne Antwort ist die Anleitung im Blog möglicherweise unvollständig.
- Wird ein Beleg in „Offen“ später von selbst zugeordnet, wenn die Zahlung eingeht? Der Text lässt das offen.

## Lücken im Prüfskript

Jede Lücke wurde an einer Kopie der echten Texte ausprobiert. Das Skript meldete jeweils 0 Verstöße. `check.py` ist unverändert.

| Lücke | Probe | Mögliche Regel |
| --- | --- | --- |
| FAQ-Antworten im Schema werden nicht mit dem Artikel verglichen, nur die Fragen | Antwort im Artikel in „Nur im teuersten Tarif.“ geändert | Antworttexte vergleichen |
| „Sie“ am Satzanfang wird übersprungen | „Sie können sich freuen.“ eingefügt | als Warnung ausgeben, weil „Sie“ dort auch die dritte Person sein kann |
| Feste Begriffe werden nicht geprüft | „KMU laden Dokumente als Uploads hoch.“ eingefügt | Spalte „Nicht“ aus `formulierungen.md` einlesen |
| Titel, Meta-Description, Betreff, Vorschautext und Button fehlen bei Du-Form und Gedankenstrichen | Betreff „Ihre Belege – einfach weiterleiten“ | Überschriften und Labels mitprüfen |
| `faq-schema.json` wird nicht auf No-Gos geprüft | „Garantiert rechtssicher“ nur im Schema | Schema-Texte mitprüfen |
| Der Button in der E-Mail wird nicht geprüft | Button gelöscht, danach mit 7 Wörtern | vorhanden und höchstens 4 Wörter |
| Eine fehlende LinkedIn-Variante fällt nicht auf | Variante B gelöscht | genau zwei Varianten verlangen |
| Ein unvollständiges Paket fällt nicht auf | Ordner nur mit `changelog.md` | Pflichtdateien je Ordner prüfen |

Dazu kommen zwei Beobachtungen ohne eigene Probe:

- Platzhalter zählen bei Wörtern und Zeichen mit. Nach dem Ausfüllen kann eine Länge kippen. Darum den Check danach noch einmal laufen lassen.
- Offene Platzhalter lassen den Check grün. Grün heißt also nicht „fertig zum Veröffentlichen“.
