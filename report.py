import csv
import json
from pathlib import Path


RESULTS_DIR = Path("results")


def export_json(report, filename="analysis_report.json"):
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    output_path = RESULTS_DIR / filename

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    return output_path


def export_csv(reports, filename="analysis_summary.csv"):
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    output_path = RESULTS_DIR / filename

    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "sequence_id",
                "length",
                "gc_content",
                "orf_count",
                "ambiguous_bases"
            ]
        )

        writer.writeheader()

        for report in reports:
            writer.writerow({
                "sequence_id": report["sequence_id"],
                "length": report["analysis"]["length"],
                "gc_content": report["analysis"]["gc_content"],
                "orf_count": len(report["orfs"]),
                "ambiguous_bases": report["analysis"]["ambiguous_bases"]
            })

    return output_path