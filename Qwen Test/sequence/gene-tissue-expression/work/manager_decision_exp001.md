# Manager Decision - Experiment 001

## Decision: EXPLORE

## Rationale
This is the first experiment for the Gene Tissue Expression Prediction task. We need to establish a baseline before any exploitation can occur. The search space is completely unexplored.

## Task Summary
- **Task**: Predict log2(TPM + 0.001) expression levels for gene-tissue pairs
- **Metric**: Pearson Correlation
- **Data**: 272K train samples (4K genes × 68 tissues), 68K test samples (1K genes × 68 tissues)
- **Split**: By gene (disjoint train/test genes)
- **Modalities**: gene_id, tissue (tabular) + promoter/cDNA sequences

## Current State
- No previous experiments
- No current best model
- All model families are unexplored

## Instruction to Idea Agent
**Mode**: EXPLORE

Propose a simple, computationally efficient baseline experiment that:
1. Tests whether tissue identity alone can predict expression variance
2. Uses a fast, interpretable model (Ridge Regression or similar)
3. Implements proper gene-level cross-validation
4. Can be executed quickly to establish a reference point

The hypothesis should be clear and testable. Avoid complex models for the first experiment - we need a solid baseline to compare against.

## Files to Create
- work/plans/idea_plan_exp001.md (Idea Agent output)

---
**Manager**: Awaiting idea agent proposal for exp001
