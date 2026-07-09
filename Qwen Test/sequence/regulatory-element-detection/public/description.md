# Regulatory Element Detection

## Overview

Classify candidate cis-regulatory elements (cCREs) into functional categories based on their genomic coordinates. Given a genomic region defined by chromosome, start, end, and length, predict the type of regulatory element it represents. This task evaluates the ability to learn the relationship between genomic location and regulatory function — a key problem in understanding gene regulation and non-coding genome function.

## Input

- **Table**:
  - **chrom**: Chromosome (e.g., chr1, chrX)
  - **start**: Genomic start coordinate (GRCh38)
  - **end**: Genomic end coordinate (GRCh38)
  - **cre_id**: ENCODE cCRE accession identifier (e.g., EH38D5645658)
  - **sequence**: DNA sequence of the regulatory element (~200-300 bp, extracted from hg38)

## Output

- **label** (str): One of five cCRE categories — `dELS` (distal enhancer-like signature), `pELS` (proximal enhancer-like signature), `PLS` (promoter-like signature), `CTCF-only` (CTCF-bound only), or `DNase-H3K4me3` (DNase with H3K4me3).

## Dataset

- **Source**: ENCODE cCRE (candidate cis-Regulatory Elements) registry
- **Training samples**: 40,000
- **Test samples**: 10,000
- **Classes**: 5 (dELS, pELS, PLS, CTCF-only, DNase-H3K4me3)
- **Split**: Random 80/20

## Evaluation Metric

- **Macro F1**: Unweighted mean of per-class F1 scores across all five regulatory element categories.

## Data Source

**Key References:**
- The ENCODE Project Consortium (2020). Expanded encyclopaedias of DNA elements in the human and mouse genomes. Nature, 583(7818), 699-710.
- Moore JE, et al. (2020). A curated benchmark of enhancer-gene interactions for evaluating enhancer-target gene prediction methods. Genome Biology, 21(1), 17.

**URLs:**
- https://screen.encodeproject.org/
- https://www.encodeproject.org/

## Submission Format

Submit a CSV with columns `id` and `label`. See `sample_submission.csv` for the exact format.
