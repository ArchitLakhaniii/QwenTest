# RNA-Protein Binding Signal Prediction

## Overview

Predict the continuous eCLIP binding signal score for RNA-protein interactions. eCLIP (enhanced CrossLinking and ImmunoPrecipitation) provides genome-wide maps of RNA-binding protein binding sites at near-nucleotide resolution. This task involves predicting the binding signal intensity from RNA sequence and genomic context.

## Input

- **id**: Unique record identifier (numeric)
- **cell_line**: Cell line used in the experiment
- **protein_id**: RNA-binding protein identifier
- **protein_seq**: Protein amino acid sequence
- **chrom**: Chromosome
- **peak_start**: Peak start position
- **peak_end**: Peak end position
- **strand**: DNA strand
- **window_start**: Analysis window start
- **window_end**: Analysis window end
- **rna_seq**: RNA sequence in the window

## Output

- **Regression**: Predict `score`, a continuous binding signal value.

## Dataset

- **Source**: ENCODE eCLIP benchmark regression dataset
- **Training samples**: 930,686 records
- **Test samples**: 232,672 records
- **Format**: CSV
- **Split**: 80/20 random train/test split

## Evaluation Metric

- **Spearman Rank Correlation**: Measures the monotonic relationship between predicted and actual binding signal scores.

## Submission Format

Submit a CSV file with columns `id` and `score`, where `score` is the predicted binding signal score. See `sample_submission.csv` for the exact format.


## Data Source

Data comes from ENCODE Phase III eCLIP-seq experiments. The dataset contains 223,349 peak-centered RNA sequence windows (101 nt) from human K562 and HepG2 cell lines (GRCh38 genome), paired with full-length RBP protein sequences. The continuous binding signal derived from strand-specific eCLIP-seq bigWig tracks serves as the regression target.

**Key References:**
- Van Nostrand et al. (2020). A large-scale binding and functional map of human RNA-binding proteins. Nature.

**Databases:**
- ENCODE Phase III
