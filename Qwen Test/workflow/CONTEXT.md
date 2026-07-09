# Project Context

This repository contains research conducted as part of the MBZUAI / GenBio AI BioXArena internship.

## Project Overview

BioXArena is a benchmark of 76 end-to-end biomedical machine learning tasks spanning multiple biological domains. Each task is provided as a self-contained package containing task descriptions, training and testing data, submission templates, and domain-specific biological inputs.

Unlike traditional ML benchmarks, solving a BioXArena task requires the complete machine learning workflow:

- understanding the biological prediction problem
- inspecting heterogeneous datasets
- designing appropriate validation strategies
- engineering useful features
- selecting and implementing suitable models
- training and evaluating models
- generating valid benchmark submissions
- documenting experimental results

Tasks span multiple biomedical modalities including:

- protein and nucleotide sequences
- molecular structures
- protein structures
- single-cell and omics datasets
- biological networks
- microscopy and medical imaging
- phenotype and disease prediction
- perturbation biology
- multimodal biological data

The repository is designed to support additional BioXArena domains over time and should remain domain-agnostic at the root level.

---

# Research Objective

The primary objective of this project is to develop a reproducible workflow for solving biomedical machine learning tasks while studying the role of human guidance in agentic AI systems.

Rather than optimizing a single benchmark task, the project investigates how structured reasoning, task understanding, validation design, feature engineering, model selection, debugging, and iterative experimentation influence performance across many biomedical ML problems.

The emphasis is on building workflows that generalize across tasks rather than producing highly specialized solutions for individual datasets.

---

# Scientific Principles

Every experiment should follow the scientific method:

1. Understand the task.
2. Formulate a hypothesis.
3. Implement one primary change.
4. Evaluate using the official benchmark metric.
5. Analyze the outcome.
6. Record findings.
7. Use the accumulated evidence to guide future experiments.

Negative results are valuable and should be documented with the same care as successful experiments.

---

# Modeling Principles

Before implementing any model:

- fully understand the prediction target
- identify the official evaluation metric
- inspect every available data source
- identify all available modalities
- understand the submission format
- inspect potential leakage sources
- select an appropriate validation strategy

Always begin with a simple, valid baseline before progressing to more sophisticated methods.

Prefer practical machine learning methods before computationally expensive foundation models unless the task characteristics clearly justify their use.

Potential model families include, when appropriate:

- Ridge / Logistic Regression
- Random Forest
- LightGBM
- XGBoost
- CatBoost
- Support Vector Machines
- Small Neural Networks
- Foundation Models
- Ensemble methods

Model selection should always be driven by the characteristics of the task rather than personal preference.

---

# Validation Principles

Reliable validation is more important than optimistic validation.

Always:

- optimize the official BioXArena metric
- inspect possible train/test leakage
- inspect duplicate or near-duplicate entities
- choose validation splits appropriate to the biological structure of the data
- validate every submission before considering model quality

Higher validation scores obtained through leakage or incorrect evaluation are considered invalid.

---

# Reproducibility

Every experiment should be independently reproducible.

Whenever possible:

- use deterministic random seeds
- save experiment configurations
- save generated features
- save cross-validation results
- save prediction files
- save experiment logs
- record the exact execution commands
- document both successful and unsuccessful experiments

Never overwrite previous experiments.

Maintain complete experiment history.

---

# Compute Strategy

Use computational resources efficiently.

Prefer inexpensive baselines before expensive approaches.

Escalate computational complexity only when supported by experimental evidence.

GPU-intensive workloads should generally be prepared for remote execution (e.g. Kaggle or Google Colab) rather than local execution unless explicitly required.

---

# Repository Organization

The repository is expected to grow over time as additional BioXArena domains are added.

Root-level files should remain general and project-wide.

Domain-specific logic, instructions, experiments, and artifacts should remain inside their respective domain or task directories.

Avoid modifying raw datasets.

Preserve experiment history whenever possible.

---

# Success Criteria

Successful experiments should:

- improve the official benchmark metric
- maintain valid submission format
- avoid data leakage
- be reproducible
- clearly document methodology
- provide useful scientific insight, regardless of whether performance improves

The long-term goal is to develop robust, generalizable methodologies for biomedical machine learning rather than optimize isolated benchmark scores.