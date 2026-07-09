# RNA Reactivity Imputation

## Overview

Impute missing RNA chemical reactivity values from partially observed icSHAPE in-vivo probing data. Chemical probing experiments measure RNA structure but often produce incomplete data due to experimental limitations. Accurate imputation of missing reactivity values enables more complete RNA structural analysis.

## Input

- **id**: Unique record identifier
- **rna_id**: RNA molecule identifier
- **sequence**: RNA nucleotide sequence
- **observed_values**: Partially observed reactivity values
- **observed_mask**: Binary mask indicating which positions have observed values
- **seq_len**: Sequence length
- **gc_frac**: GC content fraction
- **obs_coverage**: Fraction of observed positions
- **obs_mean**: Mean of observed values
- **obs_std**: Standard deviation of observed values
- **obs_val_0 .. obs_val_255**: Per-position observed reactivity values
- **obs_mask_0 .. obs_mask_255**: Per-position observation masks (1=observed, 0=missing)

## Output

- **Regression**: Predict reactivity values at 256 selected high-coverage positions (columns `target_0` through `target_255`).

## Dataset

- **Source**: icSHAPE in-vivo RNA structure probing data with masked imputation
- **Training samples**: 5,643 records
- **Test samples**: 1,411 records
- **Format**: CSV
- **Split**: Rebuilt stratified random split (80/20) by probe type for larger and more stable test coverage
- **Target construction**: Uses top-coverage target positions to reduce extreme sparsity and improve evaluation stability

## Evaluation Metric

- **Mean Per-Sample Pearson Correlation**: For each RNA, compute the Pearson correlation between predicted and true reactivity values at non-NaN target positions, then average across all samples.

## Submission Format

Submit a CSV file with columns `id`, `target_0`, `target_1`, ..., `target_255`. See `sample_submission.csv` for the exact format.


## Data Source

Data comes from GEO accession GSE74353, an icSHAPE in vivo RNA structure probing dataset in HEK293T cells. The dataset contains 7,054 samples of 512-nt RNA windows with partially observed icSHAPE measurements. The task performs masked imputation of RNA reactivity values, with 30% of observed positions withheld as prediction targets.

**Key References:**
- Lu et al. (2016). RNA duplex map in living cells reveals higher-order transcriptome structure. Cell.

**Databases:**
- GEO

**URLs:**
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE74353
