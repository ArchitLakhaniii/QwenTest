"""
Experiment exp001: Ridge Regression Baseline
Gene Tissue Expression Prediction

Hypothesis: Tissue identity combined with gene-specific baseline expression 
can achieve meaningful Pearson correlation.

Features:
- One-hot encoded tissue (68 features)
- Gene mean expression across tissues (1 feature)

Validation: GroupKFold by gene_id (5 folds)
Metric: Pearson Correlation
"""

import pandas as pd
import numpy as np
import json
from pathlib import Path
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import GroupKFold
from scipy.stats import pearsonr
import warnings
warnings.filterwarnings('ignore')

# Set random seed for reproducibility
SEED = 42
np.random.seed(SEED)

# Paths
BASE_DIR = Path(__file__).parent.parent.parent.parent
PUBLIC_DIR = BASE_DIR / "public"
EXP_DIR = Path(__file__).parent
LOGS_DIR = EXP_DIR / "logs"

print("=" * 60)
print("Experiment exp001: Ridge Baseline")
print("=" * 60)

# Load data
print("\n[1] Loading data...")
train_df = pd.read_csv(PUBLIC_DIR / "train.csv")
test_df = pd.read_csv(PUBLIC_DIR / "test.csv")

print(f"Train shape: {train_df.shape}")
print(f"Test shape: {test_df.shape}")
print(f"Unique genes in train: {train_df['gene_id'].nunique()}")
print(f"Unique genes in test: {test_df['gene_id'].nunique()}")
print(f"Unique tissues: {train_df['tissue'].nunique()}")

# Check for overlap between train and test genes
train_genes = set(train_df['gene_id'].unique())
test_genes = set(test_df['gene_id'].unique())
overlap = train_genes & test_genes
print(f"Gene overlap between train/test: {len(overlap)} (should be 0)")

# Prepare features
print("\n[2] Preparing features...")

# Compute gene mean expression from training data
gene_means = train_df.groupby('gene_id')['log2_tpm'].mean()
global_mean = train_df['log2_tpm'].mean()
print(f"Global mean log2_tpm: {global_mean:.4f}")

# Map gene means to train and test
train_df['gene_mean'] = train_df['gene_id'].map(gene_means)
test_df['gene_mean'] = test_df['gene_id'].map(gene_means)

# For test genes not in training, use global mean
test_df['gene_mean'] = test_df['gene_mean'].fillna(global_mean)

# Label encode tissue (more memory efficient than one-hot)
tissue_encoder = LabelEncoder()
train_df['tissue_encoded'] = tissue_encoder.fit_transform(train_df['tissue'])
test_df['tissue_encoded'] = tissue_encoder.transform(test_df['tissue'])

print(f"Tissue label encoded: {train_df['tissue_encoded'].nunique()} unique values")

# Combine features: tissue_encoded + gene_mean
train_features = train_df[['tissue_encoded', 'gene_mean']].values.astype(np.float32)
test_features = test_df[['tissue_encoded', 'gene_mean']].values.astype(np.float32)

print(f"Final feature shape: {train_features.shape}")

# Target
y_train = train_df['log2_tpm'].values.astype(np.float32)

# Groups for GroupKFold
groups = train_df['gene_id'].values

# Scale features
print("\n[3] Scaling features...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(train_features)
X_test_scaled = scaler.transform(test_features)

# Cross-validation with GroupKFold
print("\n[4] Running GroupKFold cross-validation...")
gkf = GroupKFold(n_splits=5)

cv_scores = []
oof_predictions = np.zeros(len(y_train))

alpha_values = [0.01, 0.1, 1.0, 10.0, 100.0]
best_alpha = 1.0
best_cv_score = -1

for alpha in alpha_values:
    fold_scores = []
    temp_oof = np.zeros(len(y_train))
    
    for fold, (train_idx, val_idx) in enumerate(gkf.split(X_train_scaled, y_train, groups)):
        X_tr, X_val = X_train_scaled[train_idx], X_train_scaled[val_idx]
        y_tr, y_val = y_train[train_idx], y_train[val_idx]
        
        model = Ridge(alpha=alpha, random_state=SEED)
        model.fit(X_tr, y_tr)
        
        y_pred = model.predict(X_val)
        corr, _ = pearsonr(y_pred, y_val)
        fold_scores.append(corr)
        temp_oof[val_idx] = y_pred
    
    mean_score = np.mean(fold_scores)
    print(f"Alpha {alpha:>6.2f}: CV Pearson r = {mean_score:.6f} (+/- {np.std(fold_scores):.6f})")
    
    if mean_score > best_cv_score:
        best_cv_score = mean_score
        best_alpha = alpha
        oof_predictions = temp_oof

print(f"\nBest alpha: {best_alpha}")
print(f"Best CV Pearson r: {best_cv_score:.6f}")

# Train final model on all training data
print("\n[5] Training final model...")
final_model = Ridge(alpha=best_alpha, random_state=SEED)
final_model.fit(X_train_scaled, y_train)

# Predict on test set
print("\n[6] Generating predictions...")
test_predictions = final_model.predict(X_test_scaled)

# Create submission
submission = pd.DataFrame({
    'id': test_df['id'],
    'log2_tpm': test_predictions
})

# Validate submission
print("\n[7] Validating submission...")
sample_sub = pd.read_csv(PUBLIC_DIR / "sample_submission.csv")
print(f"Submission shape: {submission.shape}")
print(f"Sample submission shape: {sample_sub.shape}")
print(f"ID match: {list(submission['id']) == list(sample_sub['id'])}")
print(f"Any NaN: {submission.isnull().any().any()}")
print(f"Any Inf: {np.isinf(submission['log2_tpm']).any()}")
print(f"Prediction range: [{submission['log2_tpm'].min():.4f}, {submission['log2_tpm'].max():.4f}]")

# Save results
print("\n[8] Saving results...")

# Calculate OOF metric
oof_corr, _ = pearsonr(oof_predictions, y_train)
print(f"OOF Pearson r: {oof_corr:.6f}")

# Save CV results
cv_results = {
    'experiment_id': 'exp001',
    'best_alpha': best_alpha,
    'cv_pearson_r': float(best_cv_score),
    'oof_pearson_r': float(oof_corr),
    'n_folds': 5,
    'feature_count': train_features.shape[1]
}
with open(EXP_DIR / "cv_results.json", 'w') as f:
    json.dump(cv_results, f, indent=2)
print(f"Saved: cv_results.json")

# Save submission
submission.to_csv(EXP_DIR / "submission_candidate.csv", index=False)
print(f"Saved: submission_candidate.csv")

# Save minimal OOF predictions (just essential columns)
oof_df = pd.DataFrame({
    'id': train_df['id'],
    'oof_prediction': oof_predictions
})
oof_df.to_csv(EXP_DIR / "oof_predictions.csv", index=False)
print(f"Saved: oof_predictions.csv")

print("\n" + "=" * 60)
print("EXPERIMENT COMPLETE")
print("=" * 60)
print(f"Experiment ID: exp001")
print(f"Model: Ridge Regression (alpha={best_alpha})")
print(f"CV Pearson r: {best_cv_score:.6f}")
print(f"OOF Pearson r: {oof_corr:.6f}")
print(f"Submission: submission_candidate.csv ({len(submission)} rows)")
print("=" * 60)
