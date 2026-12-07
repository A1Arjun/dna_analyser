from collections import Counter

STOP_CODONS = {"TAA", "TAG", "TGA"}


def calculate_codon_usage(orfs):
    codon_counts = Counter()

    for orf in orfs:
        sequence = orf["sequence"].upper()

        # Remove the terminal stop codon
        if sequence[-3:] in STOP_CODONS:
            sequence = sequence[:-3]

        for i in range(0, len(sequence) - 2, 3):
            codon = sequence[i:i + 3]

            if set(codon).issubset("ATGC") and codon not in STOP_CODONS:
                codon_counts[codon] += 1

    total_codons = sum(codon_counts.values())

    frequencies = {
        codon: round(count / total_codons, 4)
        for codon, count in sorted(codon_counts.items())
    } if total_codons else {}

    return {
        "total_codons": total_codons,
        "counts": dict(sorted(codon_counts.items())),
        "frequencies": frequencies
    }