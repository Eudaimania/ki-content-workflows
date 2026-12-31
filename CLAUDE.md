# Projektregeln

Dieses Repo erzeugt und prüft Marketing-Texte für die fiktive Marke Nordlicht, eine Back-Office-Software für kleine GmbHs und UGs.

## Quellen

- Regeln zur Marke stehen in `marke/`. Lies `tone-of-voice.md`, `kpis.md`, `grenzwerte.json`, `formulierungen.md` und `ki-muster.md`, für LinkedIn auch `absender.md`, bevor du einen Text schreibst oder prüfst.
- Der Aufbau je Format steht in `vorlagen/`.
- Fakten zu einem Feature kommen nur aus der jeweiligen Datei in `eingang/`. Was dort nicht steht, wird nicht behauptet.

## Arbeitsweise

- Texte auf Deutsch, Du-Form, keine Gedankenstriche.
- Keine erfundenen Zahlen, Kundennamen, Zitate oder Studien. Fehlt etwas, setze einen Platzhalter in eckigen Klammern, z. B. `[ZAHL FEHLT]` oder `[KUNDENZITAT FEHLT]`.
- Aussagen zu Steuern, Fristen oder Recht nur, wenn sie im Input stehen. Markiere sie mit `[FACHLICH PRÜFEN]`.
- Entwürfe landen in `ausgang/`, nie direkt in `eingang/` oder `marke/`.
- Zählbare Regeln (Zeichen, Wörter, No-Gos, KI-Muster, Du-Form, FAQ-Schema) prüft `pruefung/check.py`. Nutze das Skript, statt selbst zu zählen.
- Grenzwerte stehen nur in `marke/grenzwerte.json`. Schreib sie nicht zusätzlich in andere Dateien.
- Du veröffentlichst nichts. Jeder Text wird von einem Menschen freigegeben.
