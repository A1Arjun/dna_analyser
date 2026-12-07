import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord

import database


class TestDatabase(unittest.TestCase):

    def test_save_sequence(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            test_db = Path(temp_dir) / "test.db"

            with patch.object(database, "DB_PATH", test_db):
                database.init_db()

                record = SeqRecord(
                    Seq("ATGAAATAA"),
                    id="test_gene"
                )

                record_id = database.store_sequence(record)

                self.assertIsInstance(record_id, int)
                self.assertGreater(record_id, 0)


if __name__ == "__main__":
    unittest.main()