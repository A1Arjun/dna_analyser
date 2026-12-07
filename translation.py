from Bio.Seq import Seq


def translate_orf(orf_sequence):
    sequence = str(orf_sequence).upper()

    if len(sequence) % 3 != 0:
        raise ValueError("ORF length must be divisible by three.")

    protein = str(Seq(sequence).translate(to_stop=True))
    return protein


def translate_orfs(orfs):
    translated = []

    for orf in orfs:
        translated.append({
            **orf,
            "protein": translate_orf(orf["sequence"])
        })

    return translated