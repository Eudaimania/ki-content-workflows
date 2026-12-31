# KPIs

Zwei Arten von KPIs. Text-KPIs werden am Entwurf geprüft, bevor etwas veröffentlicht wird. Kanal-KPIs zeigen danach, ob ein Text funktioniert hat.

**Alle Zahlen stehen in `grenzwerte.json`.** Das Skript liest sie von dort. Wer einen Wert ändern will, ändert ihn nur in dieser Datei.

## Text-KPIs (prüfbar am Entwurf)

Was sich zählen lässt, prüft das Skript `pruefung/check.py`. Was Urteilsvermögen braucht, bewertet der Workflow `copy-check`.

| Nr. | Regel | Gilt für | Prüft |
| --- | --- | --- | --- |
| T1 | Der Nutzen steht im ersten oder zweiten Satz | Blog, E-Mail, Changelog | KI |
| T2 | Sätze bleiben im Schnitt und einzeln unter dem Grenzwert | alle | Skript |
| T3 | Jeder Fachbegriff ist beim ersten Auftreten erklärt | Blog, E-Mail | KI |
| T4 | Genau eine Handlungsaufforderung | LinkedIn, E-Mail | KI |
| T5 | Keine Formulierung aus der No-Go-Liste in `formulierungen.md` | alle | Skript |
| T6 | Jede Zahl und jede Steueraussage stammt aus dem Input oder ist markiert | alle | KI |
| T7 | Durchgehend Du-Form | alle | Skript |
| T8 | Titel und Meta-Description haben die richtige Länge | Blog | Skript |
| T9 | Die erste Zeile steht komplett vor „mehr anzeigen“ | LinkedIn | Skript |
| T10 | Der Betreff ist kurz genug | E-Mail | Skript |
| T11 | Keine KI-Muster und Gemeinplätze aus `ki-muster.md` | alle | Skript (Listen), KI (Muster) |
| T12 | Keine Ketten aus sehr kurzen Sätzen | alle | Skript |

## LinkedIn-Regeln

LinkedIn-Posts dürfen mit einer Beobachtung, einer Frage oder einer Entscheidung anfangen. Deshalb gilt T1 hier nicht. Der Nutzen muss im Post vorkommen, die Stelle ist frei.

| Nr. | Regel | Prüft |
| --- | --- | --- |
| L1 | Jeder Post gehört zu einem Absender aus `absender.md` | Skript |
| L2 | Pro Post stehen mehrere Einstiege zur Auswahl | Skript |
| L3 | Der Post beginnt mit einem dieser Einstiege | Skript |
| L4 | Die Einstiege sind wirklich verschieden, nicht dreimal derselbe Gedanke | KI |
| L5 | Die Stimme passt zum Absender und ist nicht austauschbar | KI |
| L6 | Der Nutzen kommt im Post vor | KI |

## GEO-KPIs (Sichtbarkeit in KI-Antworten)

| Nr. | Regel | Gilt für | Prüft |
| --- | --- | --- | --- |
| G1 | Abschnitt „Kurze Antwort“, der auch allein verständlich ist | Blog | Skript (Länge), KI (verständlich) |
| G2 | Zwischenüberschriften als Fragen, die Leute wirklich stellen | Blog | Skript |
| G3 | FAQ und ein passendes `faq-schema.json` (FAQPage als JSON-LD) | Blog | Skript |

Längen und Formate aus `vorlagen/` (V-Regeln) und den Verzicht auf Gedankenstriche prüft das Skript ebenfalls.

## Kanal-KPIs (nach Veröffentlichung)

| Kanal | KPI |
| --- | --- |
| Blog | Organische Klicks und Impressionen (Search Console), Registrierungen aus dem Artikel (GA4) |
| LinkedIn | Engagement-Rate, Profilbesuche, Klicks auf den Link im Kommentar |
| Kunden-E-Mail | Klickrate, Nutzung des neuen Features in den ersten 14 Tagen |
| KI-Suche | Wird Nordlicht in Antworten zu den Kernthemen genannt und verlinkt |
