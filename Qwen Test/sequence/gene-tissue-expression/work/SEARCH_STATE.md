# Search State - Gene Tissue Expression Prediction

## Current Best
- **Score**: Pearson r = 0.9058 (CV), 0.9060 (OOF)
- **Method**: Ridge Regression with tissue encoding + gene mean

## Task Information
- **Official Metric**: Pearson Correlation (returns {"raw": corr, "scaled": (corr+1)/2})
- **Task Type**: Regression - predict log2(TPM + 0.001) expression levels
- **Train Samples**: 272,000 (4,000 genes × 68 tissues)
- **Test Samples**: 68,000 (1,000 genes × 68 tissues)
- **Tissues**: 68 GTEx tissues
- **Split**: By gene (train and test genes are disjoint)

## Available Modalities
1. **Tabular**: gene_id (Ensembl identifier), tissue (categorical, 68 tissues)
2. **Sequence**: 
   - Promoter region DNA (~2.5kb): TSS −2 kb to +500 bp
   - cDNA (mRNA) transcript sequence (protein-coding genes only)

## Explored Model Families
- **Linear Models (Ridge)**: exp001 - Pearson r = 0.9058 ✓

## Unexplored Model Families
- Tree-based Models (LightGBM, XGBoost, CatBoost)
- Neural Networks (MLP)
- Sequence Models (CNN for promoter sequences)
- k-mer based features from sequences
- Transformer-based models
- Ensemble methods

## Partially Explored Directions
- **Linear models**: Only basic Ridge tested; could explore Lasso, ElasticNet, or polynomial features

## Exhausted Directions
- None yet

## Failed Experiments
- None yet

## Known Leakage Risks
- **Gene-level leakage**: Train/test split is by gene, so ensure no gene appears in both sets
- **Tissue-specific patterns**: Each gene has measurements across all 68 tissues; validation must respect gene-level splitting
- **Sequence similarity**: Genes with high sequence similarity might cause implicit leakage if not handled properly

## Known Row-Alignment Risks
- Must align predictions with test.csv row order exactly
- Submission format: id, log2_tpm

## Next Recommended Mode
**EXPLOIT** - The Ridge baseline achieved excellent performance (r ≈ 0.906). Before exploring completely different model families, we should:
1. Test if adding sequence features improves performance
2. Try non-linear models (LightGBM/XGBoost) with the same features
3. Explore feature interactions between tissue and gene expression

## Experiment History Summary
| Exp ID | Model | Features | CV Score | Status |
|--------|-------|----------|----------|--------|
| exp001 | Ridge | tissue + gene_mean | 0.9058 | PROMOTED |
