import pandas as pd
import numpy as np
import pickle

from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import KFold, cross_val_score

from catboost import CatBoostRegressor

# -----------------------------
# Load CLEANED data
# -----------------------------
df = pd.read_csv("Metro_House_Rent.csv")

# -----------------------------
# Basic safety checks
# -----------------------------
df = df.drop_duplicates()
df = df[
    (df['rooms'] > 0) &
    (df['bathroom'] > 0) &
    (df['rent_amount'] > 0)
]

# -----------------------------
# Encode categorical columns
# (for Random Forest)
# -----------------------------
categorical_cols = ["city", "area", "furniture", "animal_allowance"]
encoders = {}

for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le

# -----------------------------
# Split features and target
# -----------------------------
X = df.drop(columns=["rent_amount"])
y = df["rent_amount"]

# -----------------------------
# Cross-validation setup
# -----------------------------
kf = KFold(n_splits=5, shuffle=True, random_state=42)

# =====================================================
# 1️⃣ Random Forest Regressor
# =====================================================
rf_model = RandomForestRegressor(
    n_estimators=200,
    random_state=42,
    n_jobs=-1
)

rf_scores = cross_val_score(
    rf_model,
    X,
    y,
    scoring="neg_root_mean_squared_error",
    cv=kf
)

rf_rmse = -rf_scores.mean()

print(f"Random Forest CV RMSE: {rf_rmse:.2f}")

# Train RF on full data
rf_model.fit(X, y)

# =====================================================
# 2️⃣ CatBoost Regressor
# =====================================================
cat_model = CatBoostRegressor(
    iterations=500,
    learning_rate=0.1,
    depth=8,
    loss_function="RMSE",
    random_seed=42,
    verbose=False
)

cat_scores = cross_val_score(
    cat_model,
    X,
    y,
    scoring="neg_root_mean_squared_error",
    cv=kf
)

cat_rmse = -cat_scores.mean()

print(f"CatBoost CV RMSE: {cat_rmse:.2f}")

# Train CatBoost on full data
cat_model.fit(X, y)

# -----------------------------
# Save models and results
# -----------------------------
with open("model_rf.pkl", "wb") as f:
    pickle.dump(rf_model, f)

with open("model_catboost.pkl", "wb") as f:
    pickle.dump(cat_model, f)

with open("encoders.pkl", "wb") as f:
    pickle.dump(encoders, f)

rmse_results = {
    "RandomForest_RMSE": rf_rmse,
    "CatBoost_RMSE": cat_rmse
}

with open("rmse.pkl", "wb") as f:
    pickle.dump(rmse_results, f)

print("Training completed successfully ✅")
print("Saved: Random Forest model, CatBoost model, encoders, RMSE metrics")
