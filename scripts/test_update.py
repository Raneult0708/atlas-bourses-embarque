import datetime as dt, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import update as u
u.AUJ = dt.date(2026, 12, 28)
class T(unittest.TestCase):
    def test_formats(self):
        for s in ["15 January 2027", "January 15th, 2027", "15 janvier 2027", "15.01.2027", "the 15th of January, 2027"]:
            self.assertEqual(u.dates(s), [dt.date(2027, 1, 15)], s)
        self.assertEqual(u.dates("1er août 2027"), [dt.date(2027, 8, 1)])
        self.assertEqual(u.dates("31/02/2027"), [])
    def test_clotures(self):
        t = "Last updated 3 March 2027\nApplication deadline: 9 February 2027, 12:00 UTC\nDeadline 1 May 2025"
        self.assertEqual(u.clotures(t), [dt.date(2027, 2, 9)])
        self.assertEqual(u.clotures("Submission deadline\n31 March 2027"), [dt.date(2027, 3, 31)])
    def test_texte(self):
        self.assertEqual(u.texte("<p>a&amp;b</p><script>x</script><p>c</p>"), "a&b\nc")
    def test_fiche_auto_refuse(self):
        self.assertIsNone(u.fiche_auto({"lien": "javascript:alert(1)"}, set()))
        self.assertIsNone(u.fiche_auto({}, set()))
    def test_ia_exige_une_citation_reelle(self):
        class R: stop_reason = "end_turn"
        class M:
            def parse(self, output_format, **k):
                r = R(); r.parsed_output = output_format(date_cloture="2027-02-09", citation=M.c); return r
        class C: messages = M()
        b = {"nom": "x", "etab": "y"}
        try: import pydantic
        except ImportError: self.skipTest("pydantic absent")
        M.c = "Deadline: 9 February 2027"
        self.assertEqual(u.ia_date(C, b, "Info. Deadline: 9 February 2027."), dt.date(2027, 2, 9))
        self.assertIsNone(u.ia_date(C, b, "Aucune date ici."))
unittest.main()
