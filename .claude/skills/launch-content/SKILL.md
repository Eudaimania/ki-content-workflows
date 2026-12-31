---
name: launch-content
description: Erstellt aus einer Release-Notiz in eingang/ alle Launch-Texte (Blogartikel mit FAQ-Schema, LinkedIn-Posts je Absender, Kunden-E-Mail, Changelog) nach den Markenregeln und prüft sie danach. Nutzen, wenn ein Feature-Launch vorbereitet wird.
---

# Launch-Content aus einem Release

## Input

Die Release-Datei, die beim Aufruf genannt wird, z. B. `eingang/release-beispiel.md`. Wurde keine genannt, frag nach, welche Datei aus `eingang/` gemeint ist.

## Schritte

1. Lies die Release-Datei vollständig. Notiere für dich, welche Fakten drinstehen und was ausdrücklich fehlt.
2. Lies alle Dateien in `marke/` und `vorlagen/`. Halte dich genau an die Markierungen in den Vorlagen, das Prüfskript erkennt die Teile daran.
3. Lege einen Ordner `ausgang/<JJJJ-MM-TT>-<kurzer-slug>/` an, mit dem heutigen Datum und einem Slug aus dem Feature-Namen.
4. Schreib dort diese Dateien, jeweils nach der passenden Vorlage:
   - `blogartikel.md`
   - `faq-schema.json` mit den FAQ aus dem Blogartikel, Fragen wortgleich
   - `linkedin-post.md` mit einem Post pro Absender aus `marke/absender.md`, jeweils mit mehreren Einstiegen zur Auswahl
   - `kunden-email.md`
   - `changelog.md` mit einer Zeile
5. Wende danach den Workflow aus `.claude/skills/copy-check/SKILL.md` auf alle Dateien an und speichere das Ergebnis als `pruefbericht.md` im selben Ordner.

## Regeln

- Nur Fakten aus der Release-Datei. Fehlt eine Zahl, ein Zitat oder ein Detail, setze einen Platzhalter wie `[ZAHL FEHLT]` statt etwas zu erfinden. Das gilt auch für Erlebnisse und Gespräche in persönlichen Posts.
- Was laut Release noch nicht geht, wird nicht als Feature beschrieben. Im Blogartikel darf es ehrlich erwähnt werden.
- Überarbeite die Entwürfe nach dem Check nicht selbst. Der Bericht schlägt vor, ein Mensch entscheidet.

## Abschluss

Gib am Ende eine kurze Übersicht im Chat:
- welche Dateien angelegt wurden
- welche Platzhalter offen sind
- welche Regeln im Prüfbericht nicht erfüllt sind
