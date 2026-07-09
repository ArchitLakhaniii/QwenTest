# Idea Plan - Experiment 001

## Task Summary
- **Task**: Gene Tissue Expression Prediction
- **Goal**: Predict log2(TPM + 0.001) for gene-tissue pairs
- **Official Metric**: Pearson Correlation (raw and scaled: (corr+1)/2)
- **Train**: 272,000 samples (4,000 genes × 68 tissues)
- **Test**: 68,000 samples (1,000 genes × 68 tissues)
- **Split Strategy**: By gene (disjoint train/test genes)
- **Features**: gene_id, tissue (categorical), promoter sequences, cDNA sequences

## Current Best
- **Score**: None (first experiment)
- **Method**: None

## Search Space Coverage
| Model Family | Status |
|-------------|--------|
| Ridge Regression | UNTESTED |
| LightGBM/XGBoost | UNTESTED |
| Neural Networks | UNTESTED |
| Sequence Models (CNN) | UNTESTED |
| k-NN / Similarity | UNTESTED |
| Ensemble Methods | UNTESTED |
| Foundation Models | UNTESTED |

**Coverage**: 0% - No experiments conducted yet

## Scientific Hypothesis

**Hypothesis**: Tissue identity is the dominant predictor of gene expression levels, and a simple model using only tissue information combined with gene-specific baseline expression can achieve meaningful Pearson correlation.

**Rationale**: 
1. Each tissue has a characteristic expression profile - certain genes are consistently high/low in specific tissues
2. Genes have inherent expression levels that persist across contexts
3. The combination of "which tissue" + "what's this gene's typical expression" should capture substantial variance

**Evidence**: GTEx data shows strong tissue-specific expression patterns; housekeeping genes vs tissue-specific genes are well-documented

**What would disprove it**: If tissue-only features achieve near-zero correlation, it would suggest that gene-tissue interactions are highly non-linear and require sequence information or complex modeling

## Proposed Experiment

### Model: Ridge Regression with Tissue + Gene Mean Features

**Features**:
1. **Tissue one-hot encoding** (68 binary features)
   - Captures tissue-specific expression patterns
   
2. **Gene mean expression** (1 feature)
   - Computed from training data: mean log2_tpm for each gene across all tissues
   - Captures gene-specific baseline expression level
   
3. **Interaction term** (optional, if time permits)
   - Tissue-specific gene means (but this risks overfitting with disjoint gene split)

**Validation Strategy**:
- **GroupKFold with 5 folds**, grouped by gene_id
- Ensures no gene appears in both train and validation splits
- Matches the test setup (disjoint genes)

**Training**:
- Standardize features (StandardScaler)
- Ridge Regression with cross-validated alpha (regularization strength)
- Fast to train on 272K samples

**Prediction**:
- Apply same feature transformation to test set
- For gene mean: use training gene means (test genes are unseen, so use global mean for those)

## Why This Experiment

1. **Establishes baseline**: Simple, interpretable reference point
2. **Tests core hypothesis**: Validates whether tissue identity matters
3. **Computationally efficient**: Can run quickly, leaving budget for more complex models
4. **Proper validation**: GroupKFold respects the gene-level split
5. **Diagnostic value**: If this fails, we know we need sequence information or non-linear models

## Risks

1. **Unseen genes in test**: Test contains genes not in training; their gene_mean will be unknown
   - **Mitigation**: Use global mean expression for unseen genes
   
2. **Linear assumption**: Ridge assumes linear relationships
   - **Acceptable for baseline**: We're establishing a floor, not ceiling
   
3. **No sequence information**: Ignoring promoter/cDNA sequences
   - **Intentional**: Save sequence-based features for subsequent experiments

## Validation Strategy

```python
from sklearn.model_selection import GroupKFold
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler

# GroupKFold by gene_id ensures proper evaluation
gkf = GroupKFold(n_splits=5)
for train_idx, val_idx in gkf.split(X, y, groups=gene_ids):
    # Train and validate
```

**Metric**: Pearson correlation between predicted and true log2_tpm

## Expected Improvement

**Baseline expectation**: Pearson r ≈ 0.3-0.5
- Tissue identity alone should capture some variance
- Gene mean adds gene-specific context
- This is a conservative first step

**Success criteria**: 
- Valid submission (correct format, no NaN/Inf)
- Pearson r > 0.2 (better than predicting global mean)
- Proper cross-validation implementation

## Stop Criteria

**Continue to next experiment if**:
- Pearson r < 0.6 (room for improvement)
- Model is properly implemented but underfitting

**Consider exploiting if**:
- Pearson r > 0.6 with minimal effort (promising direction)
- Clear improvements visible (e.g., better regularization, additional features)

## Files to Create

### Implementation files:
- `work/experiments/exp001_ridge_baseline/`
  - `train.py` - Training script
  - `config.json` - Experiment configuration
  - `cv_results.json` - Cross-validation scores per fold
  - `oof_predictions.csv` - Out-of-fold predictions
  - `submission_candidate.csv` - Test predictions
  - `FINAL_REPORT.md` - Experiment summary
  - `logs/` - Training logs

### Plan file:
- `work/plans/idea_plan_exp001.md` (this file)

---

**Idea Agent**: Proposal complete. Ready for Implementation Agent to execute.
