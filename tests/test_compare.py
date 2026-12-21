import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from compare import DATA, compare, minute, read_mentions


class TimeAuditTests(unittest.TestCase):
    def setUp(self):
        self.rows = read_mentions()

    def test_one_publication(self):
        self.assertEqual(len(self.rows), 9)
        self.assertEqual({r["source_id"] for r in self.rows}, {"P1928"})
        for item in self.rows:
            self.assertEqual(item["status"], "unverified_transcription")
            self.assertEqual(item["clock_basis"], "unknown")
            self.assertEqual(item["uncertainty_min"], "unknown")

    def test_exact_pairs_share_a_source(self):
        self.assertEqual(compare(self.rows, 0), [
            ("P02", "P06", 0, "shared source"),
            ("P03", "P07", 0, "shared source"),
        ])

    def test_inclusive_pair_tolerance(self):
        self.assertEqual([len(compare(self.rows, i)) for i in (0, 1, 2, 5, 10)],
                         [2, 2, 3, 3, 8])

    def test_shared_source_family_and_unknown_independence(self):
        a, b = self.rows[1], dict(self.rows[5], source_id="another")
        self.assertEqual(compare([a, b], 0)[0][3], "shared source")
        b["source_family"] = "another"
        self.assertEqual(compare([a, b], 0)[0][3], "independence unverified")
        b["place"] = a["place"]
        self.assertEqual(compare([a, b], 0), [])

    def test_no_midnight_wrap(self):
        a, b = dict(self.rows[0], clock_hm="23:59"), dict(self.rows[3], clock_hm="00:00")
        self.assertEqual(compare([a, b], 1), [])

    def test_invalid_input(self):
        for bad in ("24:00", "05:60", "3:41", "03.41", ""):
            with self.assertRaises(ValueError):
                minute(bad)
        with self.assertRaises(ValueError):
            compare(self.rows, -1)
        with TemporaryDirectory() as folder:
            path = Path(folder) / "mentions.csv"
            original = DATA.read_text(encoding="utf-8")
            for invalid in (original.replace("P09", "P08"),
                            original.replace("P1928", ""), ""):
                path.write_text(invalid, encoding="utf-8")
                with self.assertRaises(ValueError):
                    read_mentions(path)


if __name__ == "__main__":
    unittest.main()
