import argparse
from pathlib import Path

from fasta_handler import read_fasta
from sequence_analysis import analyze_sequence
from orf_finder import find_orfs
from translation import translate_orfs
from database import (
    init_db,
    store_sequence,
    store_analysis,
    store_orfs,
    store_blast_hits
)
from report import export_json, export_csv
from blast_search import run_blast
from database import (
    init_db,
    store_sequence,
    store_analysis,
    store_orfs,
    store_blast_hits,
    clear_sequence_results
)
from codon_usage import calculate_codon_usage



def analyze_fasta(file_path, run_remote_blast=False):
    records = read_fasta(file_path)
    init_db()

    reports = []

    for record in records:
        print(f"\nAnalyzing: {record.id}")

        sequence = str(record.seq)

        # Sequence analysis
        analysis = analyze_sequence(sequence)

        # ORF detection and translation
        orfs = find_orfs(sequence)
        translated_orfs = translate_orfs(orfs)
        codon_usage = calculate_codon_usage(translated_orfs)

        # Store results in database
        db_id = store_sequence(record)
        clear_sequence_results(db_id)
        store_analysis(db_id, analysis)
        store_orfs(db_id, translated_orfs)

        # Optional remote BLAST
        blast_hits = []

        if run_remote_blast:
            print("Submitting sequence to NCBI BLAST...")
            blast_hits = run_blast(sequence)
            store_blast_hits(db_id, blast_hits)

        report = {
            "sequence_id": record.id,
            "description": record.description,
            "analysis": analysis,
            "orfs": translated_orfs,
            "codon_usage": codon_usage,
            "blast_hits": blast_hits
        }

        reports.append(report)

        print(f"Length: {analysis['length']}")
        print(f"GC content: {analysis['gc_content']}%")
        print(f"ORFs detected: {len(translated_orfs)}")

    json_path = export_json({
        "source_file": str(file_path),
        "sequence_count": len(reports),
        "results": reports
    })

    csv_path = export_csv(reports)

    print("\nAnalysis completed successfully.")
    print(f"JSON report: {json_path}")
    print(f"CSV report: {csv_path}")
    print("Database: results/bioinformatics.db")

    return reports


def main():
    parser = argparse.ArgumentParser(
        description="DNA Analyser - Bioinformatics Sequence Analysis Platform"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    analyze_parser = subparsers.add_parser(
        "analyze",
        help="Analyse sequences in a FASTA file"
    )
    analyze_parser.add_argument(
        "fasta",
        help="Path to the FASTA file"
    )
    analyze_parser.add_argument(
        "--blast",
        action="store_true",
        help="Run remote NCBI BLAST"
    )

    args = parser.parse_args()

    if args.command == "analyze":
        analyze_fasta(args.fasta, args.blast)


if __name__ == "__main__":
    main()