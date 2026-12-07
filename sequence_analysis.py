from collections import Counter


def analyze_sequence(sequence):
    sequence = str(sequence).upper()

    if not sequence:
        raise ValueError("Cannot analyze an empty sequence.")

    counts = Counter(sequence)
    length = len(sequence)

    canonical_count = sum(counts[base] for base in "ATGC")

    gc_content = (
        (counts["G"] + counts["C"]) / canonical_count * 100
        if canonical_count else 0
    )

    frequencies = {
        base: round(counts[base] / length * 100, 2)
        for base in "ATGC"
    }

    return {
        "length": length,
        "nucleotide_counts": {
            base: counts[base] for base in "ATGC"
        },
        "nucleotide_frequencies": frequencies,
        "gc_content": round(gc_content, 2),
        "ambiguous_bases": length - canonical_count
    }