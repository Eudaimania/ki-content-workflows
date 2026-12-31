#!/usr/bin/env python3
"""Prüft Entwürfe gegen die Regeln, die sich zählen lassen.

Zeichenlängen, Satzlängen, Du-Form, No-Gos, KI-Muster, Gedankenstriche und
das FAQ-Schema prüft dieses Skript. Die Grenzwerte liest es aus
marke/grenzwerte.json. Was Urteilsvermögen braucht (Nutzen zuerst,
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
KI_MUSTER = ROOT / "marke" / "ki-muster.md"
ABSENDER = ROOT / "marke" / "absender.md"
GRENZEN = json.loads((ROOT / "marke" / "grenzwerte.json").read_text(encoding="utf-8"))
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


def phrasen_muster(datei, *ueberschriften):
    """Liest alle Phrasen in deutschen Anführungszeichen aus den Abschnitten."""
    inhalt = datei.read_text(encoding="utf-8")
    teil = "\n".join(abschnitt(inhalt, u) or "" for u in ueberschriften)
    muster = []
    for phrase in re.findall(r"„([^“]+)“", teil):
        stuecke = [p.strip(" ,;:") for p in phrase.split("...") if p.strip(" ,;:")]
        regex = r"(?<!\w)" + r"[^.!?\n]{0,80}?".join(r"\s*".join(map(re.escape, s.split())) for s in stuecke)
        muster.append((phrase, re.compile(regex, re.I | re.S)))
    return muster


def no_go_muster():
    return phrasen_muster(FORMULIERUNGEN, "No-Gos")


def ki_muster():
    return phrasen_muster(KI_MUSTER, "Verbotene Formulierungen", "Gemeinplätze")


def stakkato(text):
    """Längste Kette sehr kurzer Sätze innerhalb eines Absatzes, ohne Listen."""
    grenze = GRENZEN["alle"]["stakkato_satz_max_woerter"]
    laengste = 0
    for zeile in text.splitlines():
        if re.match(r"\s*([-*]\s|\d+\.\s)", zeile):
            continue
        kette = 0
        for satz in saetze(zeile):
            kette = kette + 1 if len(woerter(satz)) <= grenze else 0
            laengste = max(laengste, kette)
    return laengste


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
        out.append(ergebnis("T2 Satzlänge", schnitt <= GRENZEN["alle"]["satz_schnitt_max_woerter"]
                            and laengster <= GRENZEN["alle"]["satz_max_woerter"],
                            f"Ø {schnitt:.1f} Wörter, längster Satz {laengster}".replace(".", ",")))

    treffer = [p for p, rx in no_go_muster() if rx.search(text)]
    out.append(ergebnis("T5 No-Gos", not treffer,
                        "keine" if not treffer else "gefunden: " + ", ".join(treffer)))

    muster = [p for p, rx in ki_muster() if rx.search(text)]
    out.append(ergebnis("T11 KI-Muster und Gemeinplätze", not muster,
                        "keine" if not muster else "gefunden: " + ", ".join(muster)))

    kette = stakkato(text)
    out.append(ergebnis("T12 Kurzsatz-Ketten", kette <= GRENZEN["alle"]["stakkato_max_in_folge"],
                        f"längste Kette {kette}"))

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
    g = GRENZEN["blog"]
    out = []
    titel = re.search(r"^#\s+(.+)$", text, re.M)
    t = titel.group(1).strip() if titel else ""
    out.append(ergebnis("T8 Titel", bool(t) and len(t) <= g["titel_max_zeichen"],
                        f"{len(t)} Zeichen (höchstens {g['titel_max_zeichen']})" if t else "kein Titel mit # gefunden"))

    meta = label(text, "Meta-Description")
    lo, hi = g["meta_min_zeichen"], g["meta_max_zeichen"]
    out.append(ergebnis("T8 Meta-Description", meta is not None and lo <= len(meta) <= hi,
                        f"{len(meta)} Zeichen (Ziel {lo} bis {hi})" if meta else "Zeile **Meta-Description** fehlt"))

    n = len(woerter(fliesstext(text)))
    lo, hi = g["woerter_min"], g["woerter_max"]
    out.append(ergebnis("V1 Länge", lo <= n <= hi, f"{n} Wörter (Ziel {lo} bis {hi})"))

    kurz = abschnitt(text, "Kurze Antwort")
    k = len(woerter(fliesstext(kurz))) if kurz else 0
    lo, hi = g["kurze_antwort_min_woerter"], g["kurze_antwort_max_woerter"]
    out.append(ergebnis("G1 Kurze Antwort", kurz is not None and lo <= k <= hi,
                        f"{k} Wörter (Ziel {lo} bis {hi})" if kurz else "Abschnitt ## Kurze Antwort fehlt"))

    fragen_h2 = [h for h in re.findall(r"^##\s+(.+?)\s*$", text, re.M) if h.endswith("?")]
    out.append(ergebnis("G2 Fragen als Zwischenüberschriften", len(fragen_h2) >= g["fragen_min"],
                        f"{len(fragen_h2)} Fragen (Ziel mindestens {g['fragen_min']})"))

    faq = abschnitt(text, "FAQ")
    faq_fragen = re.findall(r"^###\s+(.+?)\s*$", faq or "", re.M)
    out.append(ergebnis("G3 FAQ", len(faq_fragen) >= g["faq_min"],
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


def unterabschnitt(text, ueberschrift):
    m = re.search(rf"^###\s+{re.escape(ueberschrift)}\s*$(.*?)(?=^###\s|\Z)", text, re.M | re.S)
    return m.group(1).strip() if m else ""


def absender_namen():
    return re.findall(r"^##\s+(.+?)\s*$", ABSENDER.read_text(encoding="utf-8"), re.M)


def regeln_linkedin(text):
    g = GRENZEN["linkedin"]
    bekannt = absender_namen()
    namen = re.findall(r"^##\s+(.+?)\s*$", text, re.M)
    if not namen:
        return [ergebnis("L1 Absender", False, "keine Überschrift mit ## Absender gefunden")]
    out = []
    for name in namen:
        teil = abschnitt(text, name) or ""
        einstiege = [e.strip() for e in re.findall(r"^\d+\.\s+(.+)$", unterabschnitt(teil, "Einstiege"), re.M)]
        post = unterabschnitt(teil, "Post")
        erste = next((z.strip() for z in post.splitlines() if z.strip()), "")
        zu_lang = [e for e in einstiege + [erste] if len(e) > g["erste_zeile_max_zeichen"]]

        out.append(ergebnis(f"L1 Absender ({name})", name in bekannt,
                            "bekannt" if name in bekannt else "steht nicht in marke/absender.md"))
        out.append(ergebnis(f"L2 Einstiege ({name})", len(set(einstiege)) >= g["einstiege_min"],
                            f"{len(set(einstiege))} (mindestens {g['einstiege_min']})"))
        out.append(ergebnis(f"L3 Post nutzt einen Einstieg ({name})", bool(erste) and erste in einstiege,
                            "ja" if erste in einstiege else "erste Zeile steht nicht in der Liste"))
        out.append(ergebnis(f"T9 Erste Zeile ({name})", bool(erste) and not zu_lang,
                            f"{len(erste)} Zeichen, {len(zu_lang)} zu lang (höchstens {g['erste_zeile_max_zeichen']})"))
        lo, hi = g["post_min_zeichen"], g["post_max_zeichen"]
        out.append(ergebnis(f"V1 Länge ({name})", lo <= len(post) <= hi,
                            f"{len(post)} Zeichen (Ziel {lo} bis {hi})"))
        tags = len(re.findall(r"(?<!\w)#\w+", post))
        out.append(ergebnis(f"V2 Hashtags ({name})", tags <= g["hashtags_max"],
                            f"{tags} (höchstens {g['hashtags_max']})"))
    return out


def regeln_email(text):
    g = GRENZEN["email"]
    out = []
    betreff = label(text, "Betreff")
    out.append(ergebnis("T10 Betreff", bool(betreff) and len(betreff) <= g["betreff_max_zeichen"],
                        f"{len(betreff)} Zeichen (höchstens {g['betreff_max_zeichen']})" if betreff else "Zeile **Betreff** fehlt"))
    vorschau = label(text, "Vorschautext")
    lo, hi = g["vorschau_min_zeichen"], g["vorschau_max_zeichen"]
    out.append(ergebnis("V2 Vorschautext", bool(vorschau) and lo <= len(vorschau) <= hi,
                        f"{len(vorschau)} Zeichen (Ziel {lo} bis {hi})" if vorschau else "Zeile **Vorschautext** fehlt"))
    n = len(woerter(fliesstext(text)))
    out.append(ergebnis("V1 Länge", n <= g["woerter_max"], f"{n} Wörter (höchstens {g['woerter_max']})"))
    button = label(text, "Button")
    b = len(woerter(button or ""))
    out.append(ergebnis("V4 Button", 0 < b <= g["button_max_woerter"],
                        f"{b} Wörter (höchstens {g['button_max_woerter']})" if button else "Zeile **Button** fehlt"))
    abschluss = "Fragen? Antworte einfach auf diese Mail." in text
    out.append(ergebnis("V3 Standard-Abschluss", abschluss, "vorhanden" if abschluss else "fehlt"))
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
