
import unittest
from unittest.mock import patch, MagicMock

from blast_search import run_blast


class TestBlastSearch(unittest.TestCase):

    @patch("blast_search.NCBIWWW.qblast")
    def test_blast_returns_hits(self, mock_qblast):
        hsp = MagicMock()
        hsp.identities = 90
        hsp.align_length = 100
        hsp.query_start = 1
        hsp.query_end = 100
        hsp.expect = 1e-20
        hsp.bits = 150.0

        alignment = MagicMock()
        alignment.hit_id = "test_hit"
        alignment.hit_def = "Test sequence"
        alignment.hsps = [hsp]

        blast_record = MagicMock()
        blast_record.alignments = [alignment]

        handle = MagicMock()
        mock_qblast.return_value = handle

        with patch("blast_search.NCBIXML.read", return_value=blast_record):
            hits = run_blast("ATGC" * 25)

        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]["identity"], 90.0)
        self.assertEqual(hits[0]["alignment_length"], 100)
        self.assertEqual(hits[0]["hit_id"], "test_hit")
        handle.close.assert_called_once()


if __name__ == "__main__":
    unittest.main()
