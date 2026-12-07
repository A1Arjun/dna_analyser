from Bio import SeqIO
from pathlib import Path

VALID_DNA = set("ACGTRYSWKMBDHVN")


def read_fasta(file_path):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"FASTA file not found: {file_path}")

    records = list(SeqIO.parse(path, "fasta"))

    if not records:
        raise ValueError("The FASTA file contains no sequences.")

    for record in records:
        sequence = str(record.seq).upper()

        if not sequence:
            raise ValueError(f"Empty sequence found: {record.id}")

        invalid = set(sequence) - VALID_DNA
        if invalid:
            raise ValueError(
                f"Invalid DNA characters in {record.id}: {sorted(invalid)}"
            )

        record.seq = record.seq.upper()

    return records