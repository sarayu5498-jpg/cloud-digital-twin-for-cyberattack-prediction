import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    log_loss,
    matthews_corrcoef,
    cohen_kappa_score
)
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression

# Load dataset
data = pd.read_csv("training_data.csv")

X = data.drop("attack_type", axis=1)
y = data["attack_type"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LogisticRegression(max_iter=1000, multi_class="multinomial")
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)

# Metrics
print("Accuracy:", accuracy_score(y_test, y_pred))

print("\nClassification Report:\n", classification_report(y_test, y_pred))

print("\nLog Loss:", log_loss(y_test, y_prob))

print("\nMatthews Correlation Coefficient:", matthews_corrcoef(y_test, y_pred))

print("\nCohen Kappa Score:", cohen_kappa_score(y_test, y_pred))

# Cross-validation
cv_scores = cross_val_score(model, X, y, cv=5)

print("\nCross Validation Score:", cv_scores.mean())