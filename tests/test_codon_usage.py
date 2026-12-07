import unittest
from codon_usage import calculate_codon_usage


class TestCodonUsage(unittest.TestCase):

    def test_codon_counts(self):
        orfs = [
            {"sequence": "ATGAAATAA"}
        ]

        result = calculate_codon_usage(orfs)

        self.assertEqual(result["total_codons"], 2)
        self.assertEqual(result["counts"]["ATG"], 1)
        self.assertEqual(result["counts"]["AAA"], 1)

    def test_empty_orfs(self):
        result = calculate_codon_usage([])

        self.assertEqual(result["total_codons"], 0)
        self.assertEqual(result["frequencies"], {})


if __name__ == "__main__":
    unittest.main()