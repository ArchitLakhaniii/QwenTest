# Gene Tissue Expression Prediction

## Overview

Predict gene expression levels across human tissues. Given a gene identifier and a target tissue, predict the log-transformed expression level (log2 TPM). This task evaluates the ability to learn gene-tissue expression patterns — understanding which genes are expressed in which tissues and at what levels, a fundamental question in functional genomics.

## Input

- **Table**:
  - **gene_id**: Ensembl gene identifier (e.g., ENSG00000141510)
  - **tissue**: Target tissue name (one of 68 GTEx tissues, e.g., Adipose_Subcutaneous, Brain_Amygdala, Heart_Left_Ventricle)

- **Sequence** (FASTA, `gene_sequences.fasta`, **must be used as input**, indexed by `gene_id`):
  - Each gene has up to two entries keyed by `gene_id`:
    - `>{gene_id}_promoter`: Promoter region DNA sequence (TSS −2 kb to +500 bp, reverse-complemented for minus-strand genes)
    - `>{gene_id}_cdna`: Longest cDNA (mRNA) transcript sequence (available for protein-coding genes)
  - Gene expression is primarily determined by promoter/regulatory sequences and transcript structure; the tabular features alone (gene_id + tissue) are insufficient for meaningful prediction.

## Output

- **log2_tpm** (float): Log2-transformed gene expression level in the specified tissue. log2(TPM + 0.001).

## Dataset

- **Source**: GTEx (Genotype-Tissue Expression) v10 — median gene-level TPM across 68 human tissues
- **Training samples**: 272,000 (4,000 genes × 68 tissues)
- **Test samples**: 68,000 (1,000 genes × 68 tissues)
- **Tissues**: 68 human tissues
- **Split**: By gene (train and test genes are disjoint)
- **Multi-modal**: Gene identity (text) + tissue context (categorical)

## Evaluation Metric

- **Pearson Correlation**: Linear correlation between predicted and true expression values. Returns {"raw": corr, "scaled": (corr+1)/2}.

## Data Source

**Key References:**
- The GTEx Consortium (2020). The GTEx Consortium atlas of genetic regulatory effects across human tissues. Science, 369(6509), 1318-1330.

**URLs:**
- https://gtexportal.org/

## Submission Format

Submit a CSV with columns `id` and `log2_tpm`. See `sample_submission.csv` for the exact format.
