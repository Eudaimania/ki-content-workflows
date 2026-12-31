---
name: copy-check
description: Prüft einen oder mehrere Texte gegen Tone of Voice, Text-KPIs, GEO-KPIs und die Formulierungsregeln der Marke. Zählbares prüft ein Skript, den Rest bewertet Claude. Ergebnis ist ein Prüfbericht mit Fundstellen und Vorschlägen. Nutzen, bevor ein Text freigegeben wird.
---

# Copy-Check

## Input

Die Datei oder die Dateien, die beim Aufruf genannt werden. Wurde nichts genannt, frag nach.

## Schritte

1. Führe das Prüfskript aus:
   ```
   python3 pruefung/check.py <dateien>
   ```
   Übernimm seine Ergebnisse für T2, T5, T7 bis T12, L1 bis L3, G1 bis G3, die V-Regeln und die Gedankenstriche unverändert. Zähle nicht selbst nach, das Skript ist dafür zuverlässiger.
2. Lies alle Dateien in `marke/`.
3. Bewerte die Regeln, die in `kpis.md` mit „KI“ markiert sind: T1 (nicht bei LinkedIn), T3, T4, T6, die Muster aus `ki-muster.md` zu T11, bei LinkedIn L4 bis L6 und bei G1, ob die kurze Antwort allein verständlich ist.
4. Prüfe den Ton gegen „So schreiben wir“ und „So nicht“ aus `tone-of-voice.md` und die festen Begriffe aus `formulierungen.md`.

## Ausgabe

Wurde der Check von `launch-content` aufgerufen, schreib alles in die dort genannte `pruefbericht.md`. Sonst lege neben jeder geprüften Datei eine Datei `<name>-check.md` an.

Pro Datei eine Tabelle:

| Regel | Geprüft von | Ergebnis | Fundstelle | Vorschlag |
| --- | --- | --- | --- | --- |
| T1 Nutzen zuerst | KI | erfüllt / nicht erfüllt | Zitat aus dem Text | konkreter Änderungsvorschlag |
| T9 Erste Zeile | Skript | erfüllt / nicht erfüllt | Zeichenzahl | konkreter Änderungsvorschlag |

Darunter offene Platzhalter und Stellen mit `[FACHLICH PRÜFEN]` als Liste.

## Regeln

- Ändere die geprüften Texte nicht. Du schlägst vor, ein Mensch entscheidet.
- Bewerte nur, was sich am Text prüfen lässt. Ob ein Text gut ankommt, zeigen die Kanal-KPIs nach der Veröffentlichung.
