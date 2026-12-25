# Vorlage Blogartikel

**Länge** 800 bis 1.200 Wörter

Das Prüfskript erkennt die Teile an diesen Markierungen. Bitte genau so aufbauen.

```
# Titel mit Haupt-Keyword, höchstens 60 Zeichen

**Meta-Description** Nutzen plus Keyword, 140 bis 155 Zeichen

Einstieg in 2 bis 3 Sätzen. Welches Problem hat eine kleine GmbH, und was ändert sich jetzt.

## Kurze Antwort

Ein Absatz mit 30 bis 60 Wörtern, der die Hauptfrage beantwortet und auch allein verständlich ist.
KI-Systeme zitieren oft genau solche Absätze.

## Erste Frage, die Leute wirklich suchen?

## Zweite Frage?

## Dritte Frage?

## Was Nordlicht dabei übernimmt

Ein Absatz, ohne Superlative.

## FAQ

### Frage 1?

Kurze Antwort.

### Frage 2?

Kurze Antwort.

### Frage 3?

Kurze Antwort.

Eine einzige Handlungsaufforderung zum Schluss.
```

Interne Links als Platzhalter setzen, z. B. `[LINK: Ratgeber Jahresabschluss]`.

## FAQ-Schema

Zu jedem Blogartikel gehört eine Datei `faq-schema.json` im selben Ordner. Sie enthält die FAQ als JSON-LD vom Typ FAQPage. Die Fragen stehen dort wortgleich wie die `###` Überschriften im Artikel, die Antworten wie im Text.

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Frage 1?",
      "acceptedAnswer": { "@type": "Answer", "text": "Kurze Antwort." }
    }
  ]
}
```
