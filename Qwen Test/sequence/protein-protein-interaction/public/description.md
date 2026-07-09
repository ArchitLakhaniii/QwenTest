# Protein-Protein Interaction Prediction

## Overview

Predict whether two proteins physically interact based on their amino acid sequences. The dataset is derived from the HuRI (Human Reference Interactome) project, which provides experimentally validated binary protein-protein interactions determined through systematic yeast two-hybrid screening.

## Input

- **id**: Unique pair identifier (numeric)
- **ensp_A**: Ensembl protein ID for protein A
- **ensp_B**: Ensembl protein ID for protein B
- **protein_seq_A**: Amino acid sequence of protein A
- **protein_seq_B**: Amino acid sequence of protein B

## Output

- **Binary classification**: Predict the probability that the two proteins interact.
  - `label = 1`: Proteins interact
  - `label = 0`: Proteins do not interact

## Dataset

- **Source**: HuRI (Human Reference Interactome) benchmark
- **Training samples**: 82,744 protein pairs
- **Test samples**: 20,686 protein pairs
- **Format**: CSV
- **Split**: 80/20 random train/test split

## Evaluation Metric

- **ROC-AUC** (Area Under the Receiver Operating Characteristic Curve): Measures the model's ability to discriminate between interacting and non-interacting protein pairs.

## Submission Format

Submit a CSV file with columns `id` and `label`, where `label` is the predicted probability of interaction (a value between 0 and 1). See `sample_submission.csv` for the exact format.


## Data Source

Data comes from the Human Reference Interactome (HuRI), a comprehensive binary interaction map based on large-scale yeast two-hybrid (Y2H) assays. The dataset contains 103,430 protein pairs (51,715 positive + 51,715 negative) covering 8,197 unique human proteins. Protein sequences are from Ensembl canonical translations.

**Key References:**
- A reference map of the human binary protein interactome. Nature, 2020.

**Databases:**
- HuRI (Human Reference Interactome)

**URLs:**
- https://www.interactome-atlas.org/data/HuRI.tsv
