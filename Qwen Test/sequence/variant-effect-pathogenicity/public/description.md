# Variant Effect Pathogenicity Prediction

## Overview

Predict the clinical pathogenicity of single nucleotide variants (SNVs). Given a variant's genomic location, gene context, and annotation metadata, classify it as Pathogenic, Benign, or a Variant of Uncertain Significance (VUS). This task evaluates the ability to integrate genomic position, allele identity, and clinical annotation to assess variant pathogenicity — a central challenge in clinical genetics and precision medicine.

## Input

- **Table**:
  - **GeneSymbol**: HGNC gene symbol (e.g., BRCA1, TP53)
  - **Chromosome**: Chromosome number (e.g., 1, X)
  - **Start**: Genomic position (GRCh38 assembly)
  - **ReviewStatus**: ClinVar review status (e.g., "criteria provided, single submitter")
  - **OriginSimple**: Variant origin (e.g., germline, somatic)
  - **dbsnp_id**: dbSNP identifier (rs number)
  - **sequence**: DNA context sequence (±500 bp around the variant position, 1001 bp total, extracted from hg38)

## Output

- **label** (str): One of three classes — `Pathogenic`, `Benign`, or `VUS`.

## Dataset

- **Source**: ClinVar — NCBI's public archive of genomic variant interpretations
- **Training samples**: 24,000
- **Test samples**: 6,000
- **Classes**: 3 (Pathogenic, Benign, VUS) — balanced sampling (up to 10,000 per class)
- **Variant type**: Single nucleotide variants only, GRCh38 assembly
- **Split**: Random 80/20

## Evaluation Metric

- **Macro F1**: Unweighted mean of per-class F1 scores, treating all three classes equally.

## Data Source

**Key References:**
- Landrum MJ, et al. (2020). ClinVar: improvements to accessing data. Nucleic Acids Research, 48(D1), D835-D844.

**URLs:**
- https://www.ncbi.nlm.nih.gov/clinvar/

## Submission Format

Submit a CSV with columns `id` and `label`. See `sample_submission.csv` for the exact format.
