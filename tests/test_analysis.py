import unittest
from sequence_analysis import analyze_sequence
from translation import translate_orf


class TestSequenceAnalysis(unittest.TestCase):

    def test_gc_content(self):
        result = analyze_sequence("ATGC")
        self.assertEqual(result["gc_content"], 50.0)

    def test_nucleotide_counts(self):
        result = analyze_sequence("AAATGC")
        self.assertEqual(
            result["nucleotide_counts"],
            {"A": 3, "T": 1, "G": 1, "C": 1}
        )

    def test_translation(self):
        self.assertEqual(translate_orf("ATGAAATAA"), "MK")


if __name__ == "__main__":
    unittest.main()