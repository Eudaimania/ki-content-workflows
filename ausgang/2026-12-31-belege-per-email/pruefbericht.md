# Prüfbericht

Input: `eingang/release-beispiel.md`. Geprüft am 31.12.2026 mit `pruefung/check.py` und nach den mit „KI“ markierten Regeln.

Die Texte wurden nach dem Check nicht geändert. Alle Vorschläge sind offen, ein Mensch entscheidet.

## blogartikel.md

| Regel | Geprüft von | Ergebnis | Fundstelle | Vorschlag |
| --- | --- | --- | --- | --- |
| T2 Satzlänge | Skript | erfüllt | Ø 10,7 Wörter, längster Satz 18 | keiner |
| T5 No-Gos | Skript | erfüllt | keine | keiner |
| T11 KI-Muster und Gemeinplätze | Skript | erfüllt | keine | keiner |
| T12 Kurzsatz-Ketten | Skript | erfüllt | längste Kette 1 | keiner |
| T7 Du-Form | Skript | erfüllt | durchgehend Du | keiner |
| Gedankenstriche | Skript | erfüllt | keine | keiner |
| T8 Titel | Skript | erfüllt | 55 Zeichen (höchstens 60) | keiner |
| T8 Meta-Description | Skript | erfüllt | 149 Zeichen (Ziel 140 bis 155) | keiner |
| V1 Länge | Skript | erfüllt | 814 Wörter (Ziel 800 bis 1200) | keiner |
| G1 Kurze Antwort | Skript | erfüllt | 45 Wörter (Ziel 30 bis 60) | keiner |
| G2 Fragen als Zwischenüberschriften | Skript | erfüllt | 5 Fragen (Ziel mindestens 3) | keiner |
| G3 FAQ | Skript | erfüllt | 4 Fragen | keiner |
| G3 FAQ-Schema | Skript | erfüllt | gültig, 4 Fragen passen zum Artikel | keiner |
| T1 Nutzen zuerst | KI | erfüllt | „musst du nicht mehr einzeln in Nordlicht hochladen“, erster Satz | keiner |
| T3 Fachbegriffe | KI | nicht erfüllt | Die vierte Frage und nur sie sagt „Umsatz“, sonst heißt es „Banktransaktion“ | „Was passiert, wenn keine passende Banktransaktion gefunden wird?“ |
| T6 Belegte Fakten | KI | nicht erfüllt | „JPG, zum Beispiel ein Foto von einem Kassenbon“ und der Absatz zu Papierbelegen. Der Input nennt nur das Format, nicht ob fotografierte Belege erkannt werden | Beim Produktteam klären, sonst beide Stellen streichen. Achtung, ohne sie fällt der Artikel unter die Mindestlänge |
| T6 Belegte Fakten | KI | nicht erfüllt | „bevor sie bezahlt ist“ als Grund für „Offen“ ist aus dem Ablauf abgeleitet, steht nicht im Input | Beim Produktteam bestätigen lassen |
| T11 KI-Muster | KI | erfüllt | keine Auffälligkeit | keiner |
| G1 Kurze Antwort allein verständlich | KI | erfüllt | nennt Produkt, Ablauf und Formate | keiner |
| Ton und feste Begriffe | KI | nicht erfüllt | „Büromiete“ als Beispiel für regelmäßige Rechnungen, dafür kommt oft keine monatliche Rechnung | durch „Internetanbieter“ ersetzen |

Offene Platzhalter und Prüfstellen:

- `[FACHLICH PRÜFEN: Wird ein offener Beleg später automatisch zugeordnet?]`
- `[FUNDORT DER ADRESSE FEHLT]`
- `[LINK: Nordlicht öffnen oder registrieren]`
- `[LINK: Ratgeber Buchhaltung für kleine GmbHs]`
- `[STARTDATUM FEHLT]`

## linkedin-post.md

| Regel | Geprüft von | Ergebnis | Fundstelle | Vorschlag |
| --- | --- | --- | --- | --- |
| T2 Satzlänge | Skript | erfüllt | Ø 12,3 Wörter, längster Satz 21 | keiner |
| T5 No-Gos | Skript | erfüllt | keine | keiner |
| T11 KI-Muster und Gemeinplätze | Skript | erfüllt | keine | keiner |
| T12 Kurzsatz-Ketten | Skript | erfüllt | längste Kette 1 | keiner |
| T7 Du-Form | Skript | erfüllt | durchgehend Du | keiner |
| Gedankenstriche | Skript | erfüllt | keine | keiner |
| L1 Absender (Unternehmensseite) | Skript | erfüllt | bekannt | keiner |
| L2 Einstiege (Unternehmensseite) | Skript | erfüllt | 3 (mindestens 3) | keiner |
| L3 Post nutzt einen Einstieg (Unternehmensseite) | Skript | erfüllt | ja | keiner |
| T9 Erste Zeile (Unternehmensseite) | Skript | erfüllt | 87 Zeichen, 0 zu lang (höchstens 150) | keiner |
| V1 Länge (Unternehmensseite) | Skript | erfüllt | 787 Zeichen (Ziel 600 bis 1200) | keiner |
| V2 Hashtags (Unternehmensseite) | Skript | erfüllt | 2 (höchstens 3) | keiner |
| L1 Absender (Mara, Gründerin Produkt) | Skript | erfüllt | bekannt | keiner |
| L2 Einstiege (Mara, Gründerin Produkt) | Skript | erfüllt | 3 (mindestens 3) | keiner |
| L3 Post nutzt einen Einstieg (Mara, Gründerin Produkt) | Skript | erfüllt | ja | keiner |
| T9 Erste Zeile (Mara, Gründerin Produkt) | Skript | erfüllt | 89 Zeichen, 0 zu lang (höchstens 150) | keiner |
| V1 Länge (Mara, Gründerin Produkt) | Skript | erfüllt | 915 Zeichen (Ziel 600 bis 1200) | keiner |
| V2 Hashtags (Mara, Gründerin Produkt) | Skript | erfüllt | 2 (höchstens 3) | keiner |
| L1 Absender (Jonas, Gründer Vertrieb) | Skript | erfüllt | bekannt | keiner |
| L2 Einstiege (Jonas, Gründer Vertrieb) | Skript | erfüllt | 3 (mindestens 3) | keiner |
| L3 Post nutzt einen Einstieg (Jonas, Gründer Vertrieb) | Skript | erfüllt | ja | keiner |
| T9 Erste Zeile (Jonas, Gründer Vertrieb) | Skript | erfüllt | 68 Zeichen, 0 zu lang (höchstens 150) | keiner |
| V1 Länge (Jonas, Gründer Vertrieb) | Skript | erfüllt | 813 Zeichen (Ziel 600 bis 1200) | keiner |
| V2 Hashtags (Jonas, Gründer Vertrieb) | Skript | erfüllt | 2 (höchstens 3) | keiner |
| T4 Eine Handlungsaufforderung | KI | erfüllt | je Post eine, alle führen zum Link im ersten Kommentar | keiner |
| T6 Belegte Fakten | KI | nicht erfüllt | Mara: „weil die Rechnung noch gar nicht bezahlt ist“, abgeleitet wie im Blog | Beim Produktteam bestätigen lassen |
| T11 KI-Muster | KI | nicht erfüllt | Jonas: Der Post beginnt mit einer Frage und beantwortet sie zwei Sätze später selbst („Telefon, Miete, Software“) | Diese Aufzählung streichen, damit die Leute selbst antworten |
| L4 Einstiege verschieden (Unternehmensseite) | KI | nicht erfüllt | Einstieg 1 und 2 sind derselbe Gedanke, Rechnung im Postfach und nicht in der Buchhaltung | Einstieg 2 ersetzen: „Eine Mail, vier Rechnungen im Anhang: Auch das kannst du an Nordlicht weiterleiten.“ |
| L4 Einstiege verschieden (Mara, Gründerin Produkt) | KI | nicht erfüllt | Einstieg 1 und 3 sind derselbe Gedanke, es findet sich keine passende Zahlung | Einstieg 3 ersetzen: „Warum bekommst du eine Mail-Adresse von uns, wenn du Belege doch schon hochladen kannst?“ |
| L4 Einstiege verschieden (Jonas, Gründer Vertrieb) | KI | erfüllt | Einwand, Frage und Situation | keiner |
| L5 Stimme | KI | erfüllt | Unternehmensseite erklärt, Mara spricht über Grenzen, Jonas fragt knapp | Jonas: „pünktlicher als mancher Handwerker“ prüfen, Handwerksbetriebe können selbst Kunden sein |
| L6 Nutzen kommt vor | KI | erfüllt | in allen drei Posts | keiner |
| Regeln für persönliche Posts | KI | erfüllt | keine erfundenen Erlebnisse. Der Einwand bei Jonas steht in Anführungszeichen, ist aber kein echtes Zitat | Anführungszeichen weglassen, falls dieser Einstieg gewählt wird |

Offene Platzhalter und Prüfstellen:

- `[STARTDATUM FEHLT]`

## kunden-email.md

| Regel | Geprüft von | Ergebnis | Fundstelle | Vorschlag |
| --- | --- | --- | --- | --- |
| T2 Satzlänge | Skript | erfüllt | Ø 9,2 Wörter, längster Satz 15 | keiner |
| T5 No-Gos | Skript | erfüllt | keine | keiner |
| T11 KI-Muster und Gemeinplätze | Skript | erfüllt | keine | keiner |
| T12 Kurzsatz-Ketten | Skript | erfüllt | längste Kette 1 | keiner |
| T7 Du-Form | Skript | erfüllt | durchgehend Du | keiner |
| Gedankenstriche | Skript | erfüllt | keine | keiner |
| T10 Betreff | Skript | erfüllt | 41 Zeichen (höchstens 50) | keiner |
| V2 Vorschautext | Skript | erfüllt | 61 Zeichen (Ziel 40 bis 90) | keiner |
| V1 Länge | Skript | erfüllt | 129 Wörter (höchstens 200) | keiner |
| V4 Button | Skript | erfüllt | 2 Wörter (höchstens 4) | keiner |
| V3 Standard-Abschluss | Skript | erfüllt | vorhanden | keiner |
| T1 Nutzen zuerst | KI | erfüllt | erster Satz | keiner |
| T3 Fachbegriffe | KI | erfüllt | „Banktransaktion“ wird direkt erklärt | keiner |
| T4 Eine Handlungsaufforderung | KI | erfüllt | der Button „Nordlicht öffnen“ | keiner |
| T6 Belegte Fakten | KI | nicht erfüllt | „Öffne Nordlicht und kopiere deine Adresse“, der Input sagt nicht, wo die Adresse steht | Mit dem echten Fundort ersetzen |
| T11 KI-Muster | KI | erfüllt | keine Auffälligkeit | keiner |
| Ton und feste Begriffe | KI | erfüllt | keine Auffälligkeit | keiner |

Offene Platzhalter und Prüfstellen:

- `[FUNDORT DER ADRESSE FEHLT]`
- `[STARTDATUM FEHLT]`

## changelog.md

| Regel | Geprüft von | Ergebnis | Fundstelle | Vorschlag |
| --- | --- | --- | --- | --- |
| T2 Satzlänge | Skript | nicht erfüllt | Ø 24,0 Wörter, längster Satz 24 | „Neu ab [STARTDATUM FEHLT]: Leite Belege als PDF, JPG oder PNG per E-Mail weiter. Nordlicht ordnet sie der passenden Banktransaktion zu.“ |
| T5 No-Gos | Skript | erfüllt | keine | keiner |
| T11 KI-Muster und Gemeinplätze | Skript | erfüllt | keine | keiner |
| T12 Kurzsatz-Ketten | Skript | erfüllt | längste Kette 0 | keiner |
| T7 Du-Form | Skript | erfüllt | durchgehend Du | keiner |
| Gedankenstriche | Skript | erfüllt | keine | keiner |
| V1 Eine Zeile | Skript | erfüllt | 1 Zeile(n) | keiner |
| T1 Nutzen zuerst | KI | erfüllt | im ersten Satz | keiner |
| T6 Belegte Fakten | KI | erfüllt | alles aus dem Input | keiner |
| T11 KI-Muster | KI | erfüllt | keine Auffälligkeit | keiner |
| Ton und feste Begriffe | KI | erfüllt | keine Auffälligkeit | keiner |

Offene Platzhalter und Prüfstellen:

- `[STARTDATUM FEHLT]`
