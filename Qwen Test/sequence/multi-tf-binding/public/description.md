# Multi-TF Binding Prediction

## Overview

Predict whether a transcription factor (TF) binds to a given genomic region in a specific cell type. Given a candidate regulatory element, a TF name, and a cell type, predict the binary binding status. This task evaluates the ability to learn context-dependent TF binding patterns — integrating genomic location, TF identity, and cellular context — which is fundamental to understanding transcriptional regulation.

## Input

- **Table**:
  - **chrom**: Chromosome (e.g., chr1, chrX)
  - **start**: Genomic start coordinate (GRCh38)
  - **end**: Genomic end coordinate (GRCh38)
  - **cre_type**: Type of cis-regulatory element (e.g., dELS, pELS, PLS)
  - **tf_name**: Transcription factor name (e.g., MNT, ZNF24, CTCF)
  - **cell_type**: Cell type / cell line (e.g., HepG2, GM12878, MCF-7)
  - **sequence**: DNA sequence of the binding region (~350 bp, extracted from hg38)

## Output

- **binding** (float): Predicted binding probability (0 to 1). Thresholded for classification, scored by ROC-AUC.

## Dataset

- **Source**: ENCODE ChIP-seq — real transcription factor binding peaks from ENCODE experiments
- **Training samples**: 38,124
- **Test samples**: 9,532
- **Classes**: 2 (bound / unbound) — balanced ~50/50
- **Positive labels**: Derived from ENCODE ChIP-seq narrow peaks overlapping cCRE regions
- **Negative labels**: TF-region pairs with no ChIP-seq peak overlap
- **Deduplication**: One experiment per TF-tissue combination
- **Split**: Random 80/20

## Evaluation Metric

- **ROC-AUC**: Area Under the Receiver Operating Characteristic Curve. Measures discrimination between bound and unbound regions across all prediction thresholds.

## Data Source

**Key References:**
- The ENCODE Project Consortium (2020). Expanded encyclopaedias of DNA elements in the human and mouse genomes. Nature, 583(7818), 699-710.
- Dunham I, et al. (2012). An integrated encyclopedia of DNA elements in the human genome. Nature, 489(7414), 57-74.

**URLs:**
- https://www.encodeproject.org/
- https://screen.encodeproject.org/

## Submission Format

Submit a CSV with columns `id` and `binding`. See `sample_submission.csv` for the exact format.
