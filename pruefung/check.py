#!/usr/bin/env python3
"""Prüft Entwürfe gegen die Regeln, die sich zählen lassen.

Zeichenlängen, Satzlängen, Du-Form, No-Gos, Gedankenstriche und das
FAQ-Schema prüft dieses Skript. Was Urteilsvermögen braucht (Nutzen zuerst,
Ton, belegte Fakten), bewertet der Workflow copy-check.

Aufruf
    python3 pruefung/check.py                  prüft alle Entwürfe in ausgang/
    python3 pruefung/check.py pfad/datei.md    prüft einzelne Dateien

Exit-Code 1, sobald eine Regel verletzt ist. Daran erkennt die GitHub Action,
ob der Check rot oder grün wird.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORMULIERUNGEN = ROOT / "marke" / "formulierungen.md"
NICHT_PRUEFEN = {"readme.md", "pruefbericht.md"}

FORMELL = {"Sie", "Ihnen", "Ihr", "Ihre", "Ihren", "Ihrem", "Ihrer", "Ihres"}
ABKUERZUNGEN = ["z. B.", "z.B.", "d. h.", "d.h.", "u. a.", "bzw.", "ca.", "inkl.", "evtl.", "Nr.", "ggf."]
LABEL = re.compile(r"^\*\*(Meta-Description|Betreff|Vorschautext|Button)\*\*\s*(.*)$", re.M)
PLATZHALTER = re.compile(r"\[[A-ZÄÖÜ][^\]]*\]")


# ---------- Hilfsfunktionen ----------

def kanal(pfad: Path):
    name = pfad.name.lower()
    if name.startswith("blogartikel"):
        return "Blog"
    if name.startswith("linkedin"):
        return "LinkedIn"
    if name.startswith(("kunden-email", "newsletter")):
        return "E-Mail"
    if name.startswith("changelog"):
        return "Changelog"
    return None


def label(text, name):
    for m in LABEL.finditer(text):
        if m.group(1) == name:
            return m.group(2).strip()
    return None


def fliesstext(text):
    """Text ohne Überschriften, Labels, Tabellen und Markdown-Zeichen."""
    zeilen = []
    im_code = False
    for z in text.splitlines():
        s = z.strip()
        if s.startswith("```"):
            im_code = not im_code
            continue
        if im_code or not s or s.startswith(("#", "|", ">")) or LABEL.match(s):
            continue
        s = re.sub(r"^([-*]|\d+\.)\s+", "", s)
        s = s.replace("**", "").replace("__", "")
        zeilen.append(s)
    return "\n".join(zeilen)


def woerter(s):
    return re.findall(r"[0-9A-Za-zÄÖÜäöüß%]+(?:[-'][0-9A-Za-zÄÖÜäöüß]+)*", s)


def saetze(text):
    t = fliesstext(text)
    for a in ABKUERZUNGEN:
        t = t.replace(a, a.replace(".", ""))
    teile = re.split(r"(?<=[.!?])\s+|\n+", t)
    return [s for s in teile if woerter(s)]


def abschnitt(text, ueberschrift):
    """Inhalt unter einer ## Überschrift bis zur nächsten ## Überschrift."""
    m = re.search(rf"^##\s+{re.escape(ueberschrift)}\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    return m.group(1).strip() if m else None


def no_go_muster():
    inhalt = FORMULIERUNGEN.read_text(encoding="utf-8")
    teil = abschnitt(inhalt, "No-Gos") or ""
    muster = []
    for phrase in re.findall(r"„([^“]+)“", teil):
        stuecke = [p.strip(" ,;:") for p in phrase.split("...") if p.strip(" ,;:")]
        regex = r".{0,80}?".join(r"\s*".join(map(re.escape, s.split())) for s in stuecke)
        muster.append((phrase, re.compile(regex, re.I | re.S)))
    return muster


def ergebnis(regel, ok, detail):
    return {"regel": regel, "ok": ok, "detail": detail}


# ---------- Regeln für alle Kanäle ----------

def regeln_allgemein(text):
    out = []
    s = saetze(text)
    if s:
        laengen = [len(woerter(x)) for x in s]
        schnitt = sum(laengen) / len(laengen)
        laengster = max(laengen)
        out.append(ergebnis("T2 Satzlänge", schnitt <= 18 and laengster <= 30,
                            f"Ø {schnitt:.1f} Wörter, längster Satz {laengster}".replace(".", ",")))

    treffer = [p for p, rx in no_go_muster() if rx.search(text)]
    out.append(ergebnis("T5 No-Gos", not treffer,
                        "keine" if not treffer else "gefunden: " + ", ".join(treffer)))

    formell = []
    for satz in s:
        for wort in woerter(satz)[1:]:
            if wort in FORMELL:
                formell.append(wort)
    out.append(ergebnis("T7 Du-Form", not formell,
                        "durchgehend Du" if not formell else "Sie-Form: " + ", ".join(sorted(set(formell)))))

    striche = len(re.findall(r"[—–]| - ", fliesstext(text)))
    out.append(ergebnis("Gedankenstriche", striche == 0,
                        "keine" if striche == 0 else f"{striche} gefunden"))
    return out


# ---------- Regeln je Kanal ----------

def regeln_blog(text, pfad):
    out = []
    titel = re.search(r"^#\s+(.+)$", text, re.M)
    t = titel.group(1).strip() if titel else ""
    out.append(ergebnis("T8 Titel", bool(t) and len(t) <= 60,
                        f"{len(t)} Zeichen" if t else "kein Titel mit # gefunden"))

    meta = label(text, "Meta-Description")
    out.append(ergebnis("T8 Meta-Description", meta is not None and 140 <= len(meta) <= 155,
                        f"{len(meta)} Zeichen (Ziel 140 bis 155)" if meta else "Zeile **Meta-Description** fehlt"))

    n = len(woerter(fliesstext(text)))
    out.append(ergebnis("V1 Länge", 800 <= n <= 1200, f"{n} Wörter (Ziel 800 bis 1.200)"))

    kurz = abschnitt(text, "Kurze Antwort")
    k = len(woerter(fliesstext(kurz))) if kurz else 0
    out.append(ergebnis("G1 Kurze Antwort", kurz is not None and 30 <= k <= 60,
                        f"{k} Wörter (Ziel 30 bis 60)" if kurz else "Abschnitt ## Kurze Antwort fehlt"))

    fragen_h2 = [h for h in re.findall(r"^##\s+(.+?)\s*$", text, re.M) if h.endswith("?")]
    out.append(ergebnis("G2 Fragen als Zwischenüberschriften", len(fragen_h2) >= 3,
                        f"{len(fragen_h2)} Fragen (Ziel mindestens 3)"))

    faq = abschnitt(text, "FAQ")
    faq_fragen = re.findall(r"^###\s+(.+?)\s*$", faq or "", re.M)
    out.append(ergebnis("G3 FAQ", len(faq_fragen) >= 3,
                        f"{len(faq_fragen)} Fragen" if faq else "Abschnitt ## FAQ fehlt"))
    out.append(schema_check(pfad.parent / "faq-schema.json", faq_fragen))
    return out


def schema_check(pfad, faq_fragen):
    name = "G3 FAQ-Schema"
    if not pfad.exists():
        return ergebnis(name, False, "faq-schema.json fehlt")
    try:
        daten = json.loads(pfad.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return ergebnis(name, False, f"kein gültiges JSON ({e.msg}, Zeile {e.lineno})")
    if "schema.org" not in str(daten.get("@context", "")) or daten.get("@type") != "FAQPage":
        return ergebnis(name, False, "@context schema.org und @type FAQPage erwartet")
    eintraege = daten.get("mainEntity") or []
    namen = [e.get("name", "").strip() for e in eintraege]
    antworten_ok = all((e.get("acceptedAnswer") or {}).get("text", "").strip() for e in eintraege)
    if namen != [f.strip() for f in faq_fragen]:
        return ergebnis(name, False, "Fragen im Schema passen nicht zum FAQ im Artikel")
    if not antworten_ok:
        return ergebnis(name, False, "mindestens eine Antwort im Schema ist leer")
    return ergebnis(name, True, f"gültig, {len(namen)} Fragen passen zum Artikel")


def regeln_linkedin(text):
    out = []
    varianten = re.split(r"^##\s+Variante.*$", text, flags=re.M)[1:]
    if not varianten:
        varianten = [text]
    for i, v in enumerate(varianten, 1):
        zeilen = [z.strip() for z in v.strip().splitlines() if z.strip()]
        erste = zeilen[0] if zeilen else ""
        out.append(ergebnis(f"T9 Erste Zeile (Variante {i})", 0 < len(erste) <= 150, f"{len(erste)} Zeichen"))
        laenge = len(v.strip())
        out.append(ergebnis(f"V1 Länge (Variante {i})", 600 <= laenge <= 1200,
                            f"{laenge} Zeichen (Ziel 600 bis 1.200)"))
        tags = len(re.findall(r"(?<!\w)#\w+", v))
        out.append(ergebnis(f"V2 Hashtags (Variante {i})", tags <= 3, f"{tags} (höchstens 3)"))
    return out


def regeln_email(text):
    out = []
    betreff = label(text, "Betreff")
    out.append(ergebnis("T10 Betreff", betreff is not None and len(betreff) <= 50,
                        f"{len(betreff)} Zeichen" if betreff else "Zeile **Betreff** fehlt"))
    vorschau = label(text, "Vorschautext")
    out.append(ergebnis("V2 Vorschautext", vorschau is not None and 40 <= len(vorschau) <= 90,
                        f"{len(vorschau)} Zeichen (Ziel 40 bis 90)" if vorschau else "Zeile **Vorschautext** fehlt"))
    n = len(woerter(fliesstext(text)))
    out.append(ergebnis("V1 Länge", n <= 200, f"{n} Wörter (höchstens 200)"))
    out.append(ergebnis("V3 Standard-Abschluss", "Fragen? Antworte einfach auf diese Mail." in text,
                        "vorhanden" if "Fragen? Antworte einfach auf diese Mail." in text else "fehlt"))
    return out


def regeln_changelog(text):
    zeilen = [z for z in text.splitlines() if z.strip() and not z.strip().startswith("#")]
    return [ergebnis("V1 Eine Zeile", len(zeilen) == 1, f"{len(zeilen)} Zeile(n)")]


# ---------- Ablauf ----------

def pruefe(pfad: Path):
    text = pfad.read_text(encoding="utf-8")
    k = kanal(pfad)
    ergebnisse = regeln_allgemein(text)
    if k == "Blog":
        ergebnisse += regeln_blog(text, pfad)
    elif k == "LinkedIn":
        ergebnisse += regeln_linkedin(text)
    elif k == "E-Mail":
        ergebnisse += regeln_email(text)
    elif k == "Changelog":
        ergebnisse += regeln_changelog(text)
    platzhalter = sorted(set(PLATZHALTER.findall(text)))
    return k, ergebnisse, platzhalter


def dateien_aus_argumenten(args):
    if args:
        return [Path(a) for a in args]
    return sorted(p for p in (ROOT / "ausgang").rglob("*.md")
                  if p.name.lower() not in NICHT_PRUEFEN and not p.stem.endswith("-check"))


def main(args):
    dateien = dateien_aus_argumenten(args)
    if not dateien:
        print("Keine Entwürfe in ausgang/ gefunden. Nichts zu prüfen.")
        return 0
    verstoesse = 0
    for pfad in dateien:
        k, ergebnisse, platzhalter = pruefe(pfad)
        try:
            anzeige = pfad.resolve().relative_to(ROOT)
        except ValueError:
            anzeige = pfad
        print(f"\n## {anzeige} ({k or 'unbekannter Kanal'})\n")
        print("| Regel | Ergebnis | Details |")
        print("| --- | --- | --- |")
        for e in ergebnisse:
            print(f"| {e['regel']} | {'ok' if e['ok'] else 'NICHT ERFÜLLT'} | {e['detail']} |")
            verstoesse += 0 if e["ok"] else 1
        if platzhalter:
            print("\nOffene Platzhalter: " + ", ".join(platzhalter))
    print(f"\n{verstoesse} Regel(n) nicht erfüllt in {len(dateien)} Datei(en).")
    return 1 if verstoesse else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
