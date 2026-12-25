# KPIs

Zwei Arten von KPIs. Text-KPIs werden am Entwurf geprüft, bevor etwas veröffentlicht wird. Kanal-KPIs zeigen danach, ob ein Text funktioniert hat.

## Text-KPIs (prüfbar am Entwurf)

Was sich zählen lässt, prüft das Skript `pruefung/check.py`. Was Urteilsvermögen braucht, bewertet der Workflow `copy-check`.

| Nr. | Regel | Gilt für | Prüft |
| --- | --- | --- | --- |
| T1 | Der Nutzen steht im ersten oder zweiten Satz | alle | KI |
| T2 | Sätze haben im Schnitt höchstens 18 Wörter, kein Satz über 30 | alle | Skript |
| T3 | Jeder Fachbegriff ist beim ersten Auftreten erklärt | Blog, E-Mail | KI |
| T4 | Genau eine Handlungsaufforderung | LinkedIn, E-Mail | KI |
| T5 | Keine Formulierung aus der No-Go-Liste in `formulierungen.md` | alle | Skript |
| T6 | Jede Zahl und jede Steueraussage stammt aus dem Input oder ist markiert | alle | KI |
| T7 | Durchgehend Du-Form | alle | Skript |
| T8 | Titel höchstens 60 Zeichen, Meta-Description 140 bis 155 Zeichen | Blog | Skript |
| T9 | Erste Zeile höchstens 150 Zeichen, damit sie vor „mehr anzeigen“ steht | LinkedIn | Skript |
| T10 | Betreff höchstens 50 Zeichen | E-Mail | Skript |

## GEO-KPIs (Sichtbarkeit in KI-Antworten)

| Nr. | Regel | Gilt für | Prüft |
| --- | --- | --- | --- |
| G1 | Abschnitt „Kurze Antwort“ mit 30 bis 60 Wörtern, der auch allein verständlich ist | Blog | Skript (Länge), KI (verständlich) |
| G2 | Mindestens 3 Zwischenüberschriften als Fragen, die Leute wirklich stellen | Blog | Skript |
| G3 | FAQ mit mindestens 3 Fragen und ein passendes `faq-schema.json` (FAQPage als JSON-LD) | Blog | Skript |

Längen und Formate aus `vorlagen/` (V-Regeln) und den Verzicht auf Gedankenstriche prüft das Skript ebenfalls.

## Kanal-KPIs (nach Veröffentlichung)

| Kanal | KPI |
| --- | --- |
| Blog | Organische Klicks und Impressionen (Search Console), Registrierungen aus dem Artikel (GA4) |
| LinkedIn | Engagement-Rate, Profilbesuche, Klicks auf den Link im Kommentar |
| Kunden-E-Mail | Klickrate, Nutzung des neuen Features in den ersten 14 Tagen |
| KI-Suche | Wird Nordlicht in Antworten zu den Kernthemen genannt und verlinkt |
