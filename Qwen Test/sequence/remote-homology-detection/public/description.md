# Remote Homology Similarity Prediction

## Overview

Predict the structural similarity (TM-score) between pairs of protein domains based on their sequences. Remote homology detection identifies evolutionarily related proteins that have diverged beyond easily detectable sequence similarity, which is critical for functional annotation of uncharacterized proteins.

## Input

- **Table** (`train.csv` / `test.csv`):
  - **id**: Unique pair identifier (numeric)
  - **chain_1**: CATH domain identifier for protein 1
  - **chain_2**: CATH domain identifier for protein 2

- **Sequence** (FASTA, `cath-domain-seqs.fa`, **must be used as input**, indexed by `chain_1` / `chain_2`):
  - Protein sequences for all CATH domains. Match by `chain_1` / `chain_2` identifiers to retrieve the amino acid sequence for each protein in the pair.
  - Protein sequences are the sole source of biological information for predicting structural similarity; the tabular features (`chain_1`, `chain_2`) are only identifiers.

## Output

- **Regression**: Predict `tm_max`, the maximum TM-score (Template Modeling score) between the two protein domains. TM-score ranges from 0 to 1, where higher values indicate greater structural similarity.

## Dataset

- **Source**: CATH protein domain structural comparisons
- **Training samples**: 80,000 pairs
- **Test samples**: 20,000 pairs
- **Format**: CSV
- **Split**: 80/20 random train/test split on the subsampled data (from ~22.9 million pairs)

## Evaluation Metric

- **Spearman Rank Correlation**: Measures the monotonic relationship between predicted and actual TM-scores.

## Submission Format

Submit a CSV file with columns `id` and `tm_max`, where `tm_max` is the predicted TM-score. See `sample_submission.csv` for the exact format.


## Data Source

Data comes from Zenodo record 8038377, derived from the CATH database of protein domain structures. The dataset contains ~22.9 million domain pairs with TM-scores computed by TM-align as ground-truth structural similarity. Only amino acid sequences are provided as input; structural information is used only for supervision. The TM-score distribution is heavily skewed toward low values.

**Key References:**
- TM-Vec / DeepBLAST: Protein remote homology detection and structural alignment using deep learning. Nature Biotechnology.

**Databases:**
- CATH database
- Zenodo

**URLs:**
- https://zenodo.org/record/8038377
