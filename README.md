# KI-Content-Workflows

Ein kleines Setup, mit dem ich Marketing-Content mit Claude Code produziere und prüfe. Aus einem Produkt-Update werden in einem Durchgang ein Blogartikel mit FAQ-Schema, LinkedIn-Posts für mehrere Absender, eine Kunden-E-Mail und ein Changelog-Eintrag. Danach prüfen ein Skript und Claude jeden Entwurf gegen Tone of Voice, Text-KPIs, GEO-KPIs und feste Formulierungen. Bei jedem Push läuft der Check automatisch.

Die Marke ist erfunden („Nordlicht“, eine Back-Office-Software für kleine GmbHs). Das Prinzip stammt aus meiner Arbeit, wo ich ähnliche Setups mit Claude Projects nutze. Dieses Repo geht an drei Stellen weiter.

## Was es besser macht als ein reines Prompt-Setup

- **Zählen macht ein Skript, urteilen macht die KI.** Sprachmodelle verzählen sich bei Zeichen und Wörtern. Deshalb prüft `pruefung/check.py` alles Zählbare, also Titel- und Betrefflängen, Satzlängen, Du-Form, No-Go-Wörter, typische KI-Formulierungen, Gemeinplätze, Gedankenstriche und das FAQ-Schema. Claude bewertet nur, was Urteilsvermögen braucht, etwa ob der Nutzen vorne steht oder eine Zahl belegt ist.
- **Der Check läuft von selbst.** Eine GitHub Action testet bei jedem Push das Prüfskript und prüft alle Entwürfe in `ausgang/`. Ein grüner Haken heißt, die zählbaren Regeln sind erfüllt.
- **GEO ist eingebaut.** Jeder Blogartikel hat eine kurze, allein verständliche Antwort, Zwischenüberschriften als echte Fragen und eine FAQ mit passendem JSON-LD. Das Skript prüft, ob Schema und Artikel zusammenpassen.
- **Jeder Absender hat eine eigene Stimme.** Unternehmensseite und Gründer bekommen eigene Posts mit mehreren Einstiegen zur Auswahl, nach Profilen in `marke/absender.md`.
- **Grenzwerte stehen an einer Stelle.** Skript und Workflows lesen `marke/grenzwerte.json`. Wer eine Länge ändert, ändert sie nur dort.
- **Regeln liegen versioniert im Repo.** Jede Änderung an Tone of Voice oder KPIs ist nachvollziehbar.
- **Die KI schreibt den Entwurf, ein Mensch gibt frei.** Der Check schlägt Änderungen vor, umgeschrieben wird bewusst von Hand.

## Aufbau

```
CLAUDE.md                         Projektregeln, die Claude Code in jeder Sitzung liest
marke/tone-of-voice.md            Wie die Marke klingt
marke/kpis.md                     Text-, GEO- und Kanal-KPIs, jeweils mit „prüft Skript“ oder „prüft KI“
marke/grenzwerte.json             Alle Längen und Zahlen, das Skript liest sie von hier
marke/absender.md                 Stimmprofile für LinkedIn (Beispiele)
marke/ki-muster.md                Verbotene KI-Muster und Gemeinplätze
marke/formulierungen.md           Feste Begriffe, No-Gos, Aussagen mit Prüfpflicht
vorlagen/                         Aufbau für Blogartikel, LinkedIn-Post, Kunden-E-Mail
eingang/                          Inputs, z. B. Release-Notizen aus dem Produktteam
ausgang/                          Entwürfe und Prüfberichte
pruefung/check.py                 Prüfskript für alle zählbaren Regeln
pruefung/test_check.py            Tests, die zeigen, dass das Skript Fehler wirklich findet
.claude/skills/launch-content/    Workflow vom Release zu allen Launch-Texten
.claude/skills/copy-check/        Workflow, der Skript und KI-Bewertung zusammenführt
.github/workflows/copy-check.yml  Automatischer Check bei jedem Push
```

## Nutzung

Voraussetzung sind [Claude Code](https://code.claude.com/docs/en/overview) und Python 3. Im Ordner dieses Repos Claude Code starten, dann:

```
/launch-content eingang/release-beispiel.md
```

Claude Code liest Regeln und Vorlagen, legt einen Unterordner in `ausgang/` an und schreibt dort alle Entwürfe plus einen Prüfbericht.

Einzelne Texte prüfen:

```
/copy-check ausgang/<ordner>/linkedin-post.md
```

Nur das Skript, ohne Claude:

```
python3 pruefung/check.py
python3 -m unittest discover -s pruefung
```

Mit `/skills` siehst du in Claude Code, ob beide Workflows geladen sind.

## Grenzen

- Zahlen, Kundenzitate und Steueraussagen erfindet der Workflow nicht. Fehlt etwas, steht im Text ein Platzhalter wie `[ZAHL FEHLT]`.
- Google zeigt FAQ-Snippets seit 2023 nur noch für wenige Websites an. Die klare Frage-Antwort-Struktur kann trotzdem helfen, weil Suchmaschinen und KI-Systeme Inhalte so leichter zuordnen.
- Der Check bewertet Regeln, die sich am Text prüfen lassen. Ob ein Text funktioniert, zeigen erst die Kanal-KPIs.
