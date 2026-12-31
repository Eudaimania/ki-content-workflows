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


class KiMuster(unittest.TestCase):
    REGEL = "T11 KI-Muster und Gemeinplätze"

    def test_nicht_nur_sondern(self):
        r = check.regeln_allgemein("Das spart nicht nur Zeit, sondern auch Nerven.")
        self.assertFalse(status(r, self.REGEL))

    def test_auslassung_gilt_nur_im_selben_satz(self):
        r = check.regeln_allgemein("Das geht nicht nur am Rechner. Wir haben gewartet, sondern Belege aus.")
        self.assertTrue(status(r, self.REGEL))

    def test_gemeinplatz(self):
        r = check.regeln_allgemein("So bleibt dir mehr Zeit für das Wesentliche.")
        self.assertFalse(status(r, self.REGEL))

    def test_normaler_text_ist_ok(self):
        r = check.regeln_allgemein("Leite die Rechnung weiter, dann landet sie beim passenden Umsatz.")
        self.assertTrue(status(r, self.REGEL))

    def test_kurzsatz_kette(self):
        r = check.regeln_allgemein("Weiterleiten. Fertig. Kaffee trinken.")
        self.assertFalse(status(r, "T12 Kurzsatz-Ketten"))

    def test_liste_ist_keine_kette(self):
        r = check.regeln_allgemein("- PDF\n- JPG\n- PNG\n- Mehrere Anhänge")
        self.assertTrue(status(r, "T12 Kurzsatz-Ketten"))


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

    def linkedin(self, name="Unternehmensseite", erste="Einstieg eins", einstiege=("Einstieg eins", "Einstieg zwei", "Einstieg drei")):
        liste = "\n".join(f"{i}. {e}" for i, e in enumerate(einstiege, 1))
        return f"## {name}\n\n### Einstiege\n\n{liste}\n\n### Post\n\n{erste}\n\n" + "Wort " * 130 + "\n\n#GmbH"

    def test_linkedin_gueltig(self):
        self.assertTrue(all(e["ok"] for e in check.regeln_linkedin(self.linkedin())))

    def test_linkedin_unbekannter_absender(self):
        r = check.regeln_linkedin(self.linkedin(name="Praktikant"))
        self.assertFalse(status(r, "L1 Absender (Praktikant)"))

    def test_linkedin_zu_wenige_einstiege(self):
        r = check.regeln_linkedin(self.linkedin(einstiege=("Einstieg eins",)))
        self.assertFalse(status(r, "L2 Einstiege (Unternehmensseite)"))

    def test_linkedin_post_ohne_einstieg_aus_liste(self):
        r = check.regeln_linkedin(self.linkedin(erste="Etwas anderes"))
        self.assertFalse(status(r, "L3 Post nutzt einen Einstieg (Unternehmensseite)"))

    def test_linkedin_erste_zeile_zu_lang(self):
        lang = "a" * 160
        r = check.regeln_linkedin(self.linkedin(erste=lang, einstiege=(lang, "zwei", "drei")))
        self.assertFalse(status(r, "T9 Erste Zeile (Unternehmensseite)"))

    def test_button_zu_lang(self):
        r = check.regeln_email("**Betreff** Neu\n**Button** Hier jetzt sofort die Adresse ansehen")
        self.assertFalse(status(r, "V4 Button"))

    def test_betreff_zu_lang(self):
        text = "**Betreff** " + "b" * 60 + "\n**Vorschautext** " + "v" * 50 + "\n\nHallo.\n\nFragen? Antworte einfach auf diese Mail."
        r = check.regeln_email(text)
        self.assertFalse(status(r, "T10 Betreff"))
        self.assertTrue(status(r, "V3 Standard-Abschluss"))


if __name__ == "__main__":
    unittest.main()
