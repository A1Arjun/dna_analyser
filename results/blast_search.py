from Bio.Blast import NCBIWWW, NCBIXML


def run_blast(sequence, database="nt", program="blastn", max_hits=10):
    sequence = str(sequence).upper()

    if not sequence:
        raise ValueError("Cannot BLAST an empty sequence.")

    result_handle = NCBIWWW.qblast(
        program,
        database,
        sequence,
        hitlist_size=max_hits
    )

    try:
        blast_record = NCBIXML.read(result_handle)
    finally:
        result_handle.close()

    hits = []

    for alignment in blast_record.alignments:
        for hsp in alignment.hsps:

            identity = (
                hsp.identities / hsp.align_length * 100
                if hsp.align_length else 0
            )

            query_coverage = (
                (abs(hsp.query_end - hsp.query_start) + 1)
                / len(sequence) * 100
            )

            hits.append({
                "hit_id": alignment.hit_id,
                "description": alignment.hit_def,
                "identity": round(identity, 2),
                "alignment_length": hsp.align_length,
                "query_coverage": round(query_coverage, 2),
                "e_value": hsp.expect,
                "bit_score": hsp.bits
            })

    return hits