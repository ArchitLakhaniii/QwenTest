# RNA-Protein Binding Affinity Prediction

## Overview

Predict the binding affinity score between RNA sequences and RNA-binding proteins (RBPs) from RBNS (RNA Bind-n-Seq) experiments. RNA-protein interactions are fundamental to post-transcriptional gene regulation, and quantifying binding affinity is crucial for understanding RNA biology.

## Input

- **id**: Unique pair identifier (numeric)
- **protein_id**: Protein identifier
- **rna_seq**: RNA sequence
- **concentration**: Protein concentration in the experiment
- **protein_seq**: Protein amino acid sequence

## Output

- **Regression**: Predict `score`, a continuous binding affinity value.

## Dataset

- **Source**: RBNS pairs with reviewed protein sequences
- **Training samples**: 39,321 RNA-protein pairs
- **Test samples**: 9,831 RNA-protein pairs
- **Format**: CSV
- **Split**: 80/20 random train/test split

## Evaluation Metric

- **Spearman Rank Correlation**: Measures the monotonic relationship between predicted and actual binding affinity scores.

## Submission Format

Submit a CSV file with columns `id` and `score`, where `score` is the predicted binding affinity score. See `sample_submission.csv` for the exact format.


## Data Source

Data comes from ENCODE RNA Bind-n-Seq (RBNS) experiments. The dataset contains 49,152 RNA-protein binding measurements across 3 proteins, with RNA 7-mer sequences paired with full-length RBP amino acid sequences from UniProt (Swiss-Prot). Binding affinity is represented by RBNS enrichment at high protein concentration (1090 nM).

**Key References:**
- Lambert N, Robertson A, Jangi M, McGeary S, Sharp PA, Burge CB (2014). RNA Bind-n-Seq: quantitative assessment of the sequence and structural binding specificity of RNA binding proteins. Molecular Cell, 54(5), 887-900.

**Databases:**
- ENCODE

**URLs:**
- https://www.encodeproject.org/publications/483770c2-483f-4f5f-8543-7fa6bbc3c22b/
