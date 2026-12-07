from Bio.Seq import Seq

START_CODON = "ATG"
STOP_CODONS = {"TAA", "TAG", "TGA"}


def find_orfs(sequence, min_length=0):
    sequence = str(sequence).upper()

    if min_length < 0:
        raise ValueError("Minimum length cannot be negative.")

    results = []
    length = len(sequence)

    strands = [
        ("+", sequence),
        ("-", str(Seq(sequence).reverse_complement()))
    ]

    for strand, strand_sequence in strands:
        for frame in range(3):
            for start in range(frame, len(strand_sequence) - 2, 3):

                if strand_sequence[start:start + 3] != START_CODON:
                    continue

                for stop in range(start + 3, len(strand_sequence) - 2, 3):
                    codon = strand_sequence[stop:stop + 3]

                    if codon in STOP_CODONS:
                        end = stop + 3
                        orf_sequence = strand_sequence[start:end]

                        if len(orf_sequence) >= min_length:
                            if strand == "+":
                                original_start = start + 1
                                original_end = end
                            else:
                                original_start = length - end + 1
                                original_end = length - start

                            results.append({
                                "start": original_start,
                                "end": original_end,
                                "strand": strand,
                                "frame": frame + 1,
                                "length": len(orf_sequence),
                                "sequence": orf_sequence
                            })

                        break

    return sorted(
        results,
        key=lambda item: (item["start"], item["end"], item["strand"])
    )