import sqlite3
import json
from pathlib import Path

from contextlib import contextmanager


DB_PATH = Path("results") / "bioinformatics.db"


@contextmanager
def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")

    try:
        yield connection
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def init_db():
    with get_connection() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS sequences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sequence_id TEXT NOT NULL,
                sequence TEXT NOT NULL,
                length INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );

            CREATE TABLE IF NOT EXISTS analyses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sequence_id INTEGER NOT NULL,
                results TEXT NOT NULL,
                FOREIGN KEY (sequence_id)
                    REFERENCES sequences(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS orfs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sequence_id INTEGER NOT NULL,
                start INTEGER NOT NULL,
                end INTEGER NOT NULL,
                strand TEXT NOT NULL,
                frame INTEGER NOT NULL,
                length INTEGER NOT NULL,
                sequence TEXT NOT NULL,
                protein TEXT,
                FOREIGN KEY (sequence_id)
                    REFERENCES sequences(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS blast_hits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sequence_id INTEGER NOT NULL,
                hit_id TEXT,
                description TEXT,
                identity REAL,
                e_value REAL,
                FOREIGN KEY (sequence_id)
                    REFERENCES sequences(id) ON DELETE CASCADE
            );
        """)
        existing_columns = {
            row[1]
            for row in conn.execute("PRAGMA table_info(blast_hits)")
        }

        new_columns = {
            "alignment_length": "INTEGER",
            "query_coverage": "REAL",
            "bit_score": "REAL"
        }

        for column, data_type in new_columns.items():
            if column not in existing_columns:
                conn.execute(
                    f"ALTER TABLE blast_hits ADD COLUMN "
                    f"{column} {data_type}"
                )


def store_sequence(record):
    with get_connection() as conn:
        existing = conn.execute(
            """
            SELECT id FROM sequences
            WHERE sequence_id = ?
            ORDER BY id DESC LIMIT 1
            """,
            (record.id,)
        ).fetchone()

        if existing:
            sequence_db_id = existing[0]

            conn.execute(
                """
                UPDATE sequences
                SET sequence = ?, length = ?
                WHERE id = ?
                """,
                (str(record.seq), len(record.seq), sequence_db_id)
            )

            return sequence_db_id

        cursor = conn.execute(
            """
            INSERT INTO sequences (sequence_id, sequence, length)
            VALUES (?, ?, ?)
            """,
            (record.id, str(record.seq), len(record.seq))
        )

        return cursor.lastrowid

def clear_sequence_results(sequence_db_id):
    with get_connection() as conn:
        for table in ("analyses", "orfs", "blast_hits"):
            conn.execute(
                f"DELETE FROM {table} WHERE sequence_id = ?",
                (sequence_db_id,)
            )

def store_analysis(sequence_db_id, analysis):
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO analyses (sequence_id, results)
            VALUES (?, ?)
            """,
            (sequence_db_id, json.dumps(analysis))
        )


def store_orfs(sequence_db_id, orfs):
    with get_connection() as conn:
        for orf in orfs:
            conn.execute(
                """
                INSERT INTO orfs
                (sequence_id, start, end, strand, frame,
                 length, sequence, protein)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    sequence_db_id,
                    orf["start"],
                    orf["end"],
                    orf["strand"],
                    orf["frame"],
                    orf["length"],
                    orf["sequence"],
                    orf.get("protein")
                )
            )


def store_blast_hits(sequence_db_id, hits):
    with get_connection() as conn:
        for hit in hits:
            conn.execute(
                """
                INSERT INTO blast_hits
                (sequence_id, hit_id, description, identity,
                 e_value, alignment_length, query_coverage, bit_score)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    sequence_db_id,
                    hit.get("hit_id"),
                    hit.get("description"),
                    hit.get("identity"),
                    hit.get("e_value"),
                    hit.get("alignment_length"),
                    hit.get("query_coverage"),
                    hit.get("bit_score")
                )
            )