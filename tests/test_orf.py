import unittest
from orf_finder import find_orfs


class TestORFFinder(unittest.TestCase):

    def test_forward_strand_orf(self):
        results = find_orfs("ATGAAATAA")

        self.assertTrue(any(
            item["start"] == 1
            and item["end"] == 9
            and item["strand"] == "+"
            for item in results
        ))

    def test_reverse_strand_orf(self):
        results = find_orfs("TTATTTCAT")

        self.assertTrue(any(
            item["start"] == 1
            and item["end"] == 9
            and item["strand"] == "-"
            for item in results
        ))

    def test_orf_in_second_reading_frame(self):
        results = find_orfs("AATGAAATAA")

        self.assertTrue(any(
            item["start"] == 2
            and item["end"] == 10
            and item["frame"] == 2
            and item["strand"] == "+"
            for item in results
        ))

    def test_no_orf(self):
        self.assertEqual(find_orfs("AAAAAAAAA"), [])


if __name__ == "__main__":
    unittest.main()