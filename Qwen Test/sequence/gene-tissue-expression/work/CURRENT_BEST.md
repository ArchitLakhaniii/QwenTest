# Current Best Model - Gene Tissue Expression Prediction

**Status**: Active experiment promoted as baseline

## Current Champion
- **Experiment ID**: exp001
- **Method**: Ridge Regression
- **Score**: Pearson r = 0.9058 (CV), 0.9060 (OOF)
- **Features**: Label-encoded tissue + gene mean expression
- **Validation**: GroupKFold (5 folds) by gene_id

## Why Promoted
- First valid experiment with proper cross-validation
- Strong baseline performance for a simple linear model
- Valid submission format verified
- No data leakage detected
- Reproducible with fixed random seed

## Artifacts
- **Training Script**: `work/experiments/exp001_ridge_baseline/train.py`
- **CV Results**: `work/experiments/exp001_ridge_baseline/cv_results.json`
- **Submission**: `work/experiments/exp001_ridge_baseline/submission_candidate.csv`
- **Final Report**: `work/experiments/exp001_ridge_baseline/FINAL_REPORT.md`

## Requirements for Promotion
- Valid submission format (id, log2_tpm) ✓
- Trustworthy cross-validation ✓
- Correct Pearson correlation metric calculation ✓
- Meaningful improvement over previous best (or first valid result) ✓

---

## Previous Best
None (first experiment)
