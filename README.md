# # DNA Analyser — Bioinformatics Sequence Analysis Platform

A Python-based bioinformatics application for analysing DNA sequences from FASTA files. It combines sequence statistics, six-frame ORF detection, protein translation, codon usage analysis, SQLite storage, report generation and optional NCBI BLAST searches.

## Features

- **FASTA Processing:** Read and validate single or multiple DNA sequences.
- **Sequence Analysis:** Calculate sequence length, nucleotide counts, nucleotide frequencies and GC content.
- **ORF Detection:** Identify complete ATG-to-stop-codon ORFs across all six reading frames.
- **Protein Translation:** Translate detected ORFs into amino acid sequences.
- **Codon Usage:** Calculate codon counts and frequencies from predicted ORFs.
- **NCBI BLAST:** Optionally submit sequences to NCBI's remote BLAST service.
- **Database Storage:** Store sequences, analysis results, ORFs and BLAST hits in SQLite.
- **Reports:** Export results as JSON and CSV files.

## Technology Stack

- Python
- Biopython
- SQLite
- NCBI BLAST
- JSON and CSV

## Project Structure

```text
dna_analyser/
│
├── main.py
├── fasta_handler.py
├── sequence_analysis.py
├── orf_finder.py
├── translation.py
├── codon_usage.py
├── blast_search.py
├── database.py
├── report.py
│
├── tests/
│   ├── test_analysis.py
│   ├── test_orf.py
│   ├── test_database.py
│   └── test_codon_usage.py
│
├── data/
│   └── sample.fasta
│
├── results/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/A1Arjun/dna_analyser.git
cd dna_analyser
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Analyse a FASTA file:

```bash
python main.py analyze data/sample.fasta
```

Analyse another FASTA file:

```bash
python main.py analyze multipleseq.fasta
```

Run an optional remote NCBI BLAST search:

```bash
python main.py analyze data/sample.fasta --blast
```

BLAST requires an internet connection and submits the sequence to NCBI.

## Output

The application generates:

- `results/analysis_report.json` — detailed sequence analysis, ORFs, translations and codon usage.
- `results/analysis_summary.csv` — summary of sequence statistics.
- `results/bioinformatics.db` — SQLite database containing stored results.

## Testing

Run the automated test suite:

```bash
python -m unittest discover -s tests -v
```

## Scientific Notes and Limitations

- GC content is calculated using unambiguous A, T, G and C bases.
- ORF detection identifies complete ATG-to-stop-codon candidates in six reading frames. Predicted ORFs are not necessarily experimentally confirmed genes.
- Overlapping ORFs may be reported separately.
- Codon usage is calculated from predicted ORFs, so overlapping regions can contribute more than once.
- Remote BLAST results depend on NCBI service availability and the selected database.

## Author

**Arjun**

GitHub: [A1Arjun](https://github.com/A1Arjun)

## Project Status

Developed as a bioinformatics learning and portfolio project. Further improvements will include enhanced sequence annotation, more comprehensive validation and expanded testing.
