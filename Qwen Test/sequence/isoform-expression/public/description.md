# RNA Isoform Expression Prediction

## Overview

Predict transcript isoform expression levels across 30 human tissues. Given a transcript's RNA and protein sequences along with genomic context (chromosome, position, strand), predict tissue-specific expression patterns. This task evaluates the ability to learn sequence-to-expression relationships — understanding how RNA/protein sequence features determine where and how much a transcript is expressed.

## Input

- **Table** (`train.csv` / `test.csv`):
  - **id**: Unique record identifier
  - **transcript_id**: Ensembl transcript identifier (key for linking to sequence files)
  - **gene_id**: Ensembl gene identifier
  - **chromosome**: Chromosome number
  - **tss, tes**: Transcription start and end sites (genomic coordinates)
  - **strand**: Transcription direction (+ or -)
  - **rna_seq_len**: RNA transcript length in nucleotides
  - **protein_seq_len**: Protein sequence length in amino acids (0 for non-coding)

- **Sequence files** in `public/sequences/` (**must be used as input**, indexed by `transcript_id`):
  - **`rna_sequences.fasta`**: Full spliced RNA sequences for all transcripts. Match by `transcript_id`.
  - **`protein_sequences.fasta`**: Translated protein sequences for coding transcripts. Match by `transcript_id`. Non-coding transcripts have no entry.

### How to use:
1. Read `train.csv` / `test.csv` for metadata and labels
2. Load sequences from FASTA files using BioPython or similar: `SeqIO.to_dict(SeqIO.parse('sequences/rna_sequences.fasta', 'fasta'))`
3. Join by `transcript_id` to get the RNA/protein sequence for each row
4. Build features from sequences (e.g., k-mer frequencies, embeddings) + metadata

## Output

- **Multi-output regression**: Predict expression levels for 30 GTEx tissues (columns `labels_0` through `labels_29`), in log2(0.0001 + TPM) scale.

## Dataset

- **Source**: GenBio AI / GTEx
- **Training samples**: 179,606 transcripts
- **Test samples**: 6,555 transcripts
- **Split**: Chromosome-based (train: chr1-20, test: chr21-22)
- **Output dimensions**: 30 tissue expression values
- **Multi-modal**: RNA sequence (FASTA) + protein sequence (FASTA) + genomic metadata (CSV)

## Evaluation Metric

- **Mean Spearman Correlation**: Average Spearman rank correlation computed per-tissue across all 30 expression outputs. Higher is better (max 1.0).

## Data Source

Data comes from the GenBio AI dataset for transcript isoform expression prediction, combining Ensembl transcript annotations with GTEx tissue expression data.

**Databases:**
- GTEx
- Ensembl

**URLs:**
- https://huggingface.co/datasets/genbio-ai/transcript_isoform_expression_prediction

## Submission Format

Submit a CSV file with columns `id`, `labels_0`, `labels_1`, ..., `labels_29`, where each label column contains the predicted expression level for that tissue. See `sample_submission.csv` for the exact format.
