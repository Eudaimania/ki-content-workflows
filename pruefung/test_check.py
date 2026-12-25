"""Tests, die zeigen, dass das Prüfskript Fehler wirklich findet.

Aufruf: python3 -m unittest discover -s pruefung
"""
import json
import tempfile
import unittest
from pathlib import Path

import check


def status(ergebnisse, regel):
    for e in ergebnisse:
        if e["regel"] == regel:
            return e["ok"]
    raise AssertionError(f"Regel {regel} wurde nicht geprüft")


class AllgemeineRegeln(unittest.TestCase):
    def test_no_go_wird_gefunden(self):
        r = check.regeln_allgemein("Mit Nordlicht ist deine Buchhaltung garantiert erledigt.")
        self.assertFalse(status(r, "T5 No-Gos"))

    def test_no_go_mit_auslassung(self):
        r = check.regeln_allgemein("Wir freuen uns sehr, heute ein neues Feature bekanntzugeben.")
        self.assertFalse(status(r, "T5 No-Gos"))

    def test_sie_form_wird_gefunden(self):
        r = check.regeln_allgemein("Ab heute können Sie Belege per Mail schicken.")
        self.assertFalse(status(r, "T7 Du-Form"))

    def test_du_form_ist_ok(self):
        r = check.regeln_allgemein("Ab heute kannst du Belege per Mail schicken. Sie landen sofort im richtigen Ordner.")
        self.assertTrue(status(r, "T7 Du-Form"))

    def test_gedankenstrich_wird_gefunden(self):
        r = check.regeln_allgemein("Belege kommen an – und sind sofort zugeordnet.")
        self.assertFalse(status(r, "Gedankenstriche"))

    def test_zu_langer_satz(self):
        satz = " ".join(["Wort"] * 35) + "."
        r = check.regeln_allgemein(satz)
        self.assertFalse(status(r, "T2 Satzlänge"))


class KanalRegeln(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ordner = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def blog(self, titel="Belege per Mail weiterleiten"):
        return (f"# {titel}\n\n**Meta-Description** " + "x" * 150 + "\n\n"
                "## Kurze Antwort\n\n" + " ".join(["wort"] * 40) + ".\n\n"
                "## FAQ\n\n### Welche Formate gehen?\n\nPDF, JPG und PNG.\n\n"
                "### Gehen mehrere Anhänge?\n\nJa.\n\n### Was passiert ohne Treffer?\n\nDer Beleg landet in Offen.\n")

    def schema(self, fragen):
        return {"@context": "https://schema.org", "@type": "FAQPage",
                "mainEntity": [{"@type": "Question", "name": f,
                                "acceptedAnswer": {"@type": "Answer", "text": "Antwort"}} for f in fragen]}

    def test_titel_zu_lang(self):
        pfad = self.ordner / "blogartikel.md"
        r = check.regeln_blog(self.blog(titel="T" * 70), pfad)
        self.assertFalse(status(r, "T8 Titel"))

    def test_schema_passt_zum_faq(self):
        pfad = self.ordner / "blogartikel.md"
        fragen = ["Welche Formate gehen?", "Gehen mehrere Anhänge?", "Was passiert ohne Treffer?"]
        (self.ordner / "faq-schema.json").write_text(json.dumps(self.schema(fragen)), encoding="utf-8")
        r = check.regeln_blog(self.blog(), pfad)
        self.assertTrue(status(r, "G3 FAQ-Schema"))
        self.assertTrue(status(r, "G1 Kurze Antwort"))

    def test_schema_passt_nicht(self):
        pfad = self.ordner / "blogartikel.md"
        (self.ordner / "faq-schema.json").write_text(json.dumps(self.schema(["Andere Frage?"])), encoding="utf-8")
        r = check.regeln_blog(self.blog(), pfad)
        self.assertFalse(status(r, "G3 FAQ-Schema"))

    def test_schema_fehlt(self):
        r = check.regeln_blog(self.blog(), self.ordner / "blogartikel.md")
        self.assertFalse(status(r, "G3 FAQ-Schema"))

    def test_linkedin_erste_zeile_zu_lang(self):
        text = "## Variante A\n\n" + "a" * 160 + "\n\nRest des Posts."
        r = check.regeln_linkedin(text)
        self.assertFalse(status(r, "T9 Erste Zeile (Variante 1)"))

    def test_betreff_zu_lang(self):
        text = "**Betreff** " + "b" * 60 + "\n**Vorschautext** " + "v" * 50 + "\n\nHallo.\n\nFragen? Antworte einfach auf diese Mail."
        r = check.regeln_email(text)
        self.assertFalse(status(r, "T10 Betreff"))
        self.assertTrue(status(r, "V3 Standard-Abschluss"))


if __name__ == "__main__":
    unittest.main()
