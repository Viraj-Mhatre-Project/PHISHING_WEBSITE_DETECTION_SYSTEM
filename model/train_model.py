import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix

# =========================
# Phase 1: Load Dataset
# =========================
df = pd.read_csv("../datasets/phishing.csv")

print("Dataset Loaded Successfully")
print("Original Shape:", df.shape)

# =========================
# Phase 2: Select REAL-TIME URL Features ONLY
# =========================
FEATURES = [
    "NumDots",
    "UrlLength",
    "NumDash",
    "AtSymbol",
    "IpAddress",
    "SubdomainLevel",
    "NoHttps"
]

X = df[FEATURES]
y = df["CLASS_LABEL"]

print("Using Features:", FEATURES)
print("Feature Shape:", X.shape)

# =========================
# Train-Test Split
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training samples:", X_train.shape[0])
print("Testing samples:", X_test.shape[0])

# =========================
# Model Training (Random Forest)
# =========================
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)
model.fit(X_train, y_train)

# =========================
# Model Evaluation
# =========================
y_pred = model.predict(X_test)

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# =========================
# Save Model
# =========================
joblib.dump(model, "phishing_url_model.pkl")
print("\nModel saved successfully as phishing_url_model.pkl")
