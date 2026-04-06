import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.svm import SVC

from sklearn.metrics import (
    accuracy_score,
    log_loss,
    matthews_corrcoef,
    cohen_kappa_score,
    confusion_matrix,
    ConfusionMatrixDisplay
)

from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

# Load dataset
data = pd.read_csv("training_data.csv")

X = data.drop("attack_type", axis=1)
y = data["attack_type"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Define models
models = {
    "Logistic Regression": Pipeline([("scaler", StandardScaler()),("model",LogisticRegression(max_iter = 1000))]),
    "Gradient Boosting": GradientBoostingClassifier(n_estimators=100,learning_rate=0.1,max_depth=3,random_state=42),
    "SVM": Pipeline([("scaler",StandardScaler()),("model",SVC(probability=True))])
}

results = {}

# Train and evaluate each model
for name, model in models.items():
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)

    # Metrics
    acc = accuracy_score(y_test, y_pred)
    ll = log_loss(y_test, y_prob)
    mcc = matthews_corrcoef(y_test, y_pred)
    kappa = cohen_kappa_score(y_test, y_pred)
    cv = cross_val_score(model, X, y, cv=5).mean()

    results[name] = {
        "Accuracy":acc,
        "Log Loss": ll,
        "MCC": mcc,
        "Kappa": kappa,
        "CV Score": cv
    }

    print(f"\n{name} Results:")
    print("Accuracy:",acc)
    print("Log Loss:", ll)
    print("MCC:", mcc)
    print("Kappa:", kappa)
    print("Cross Validation:", cv)

    # Confusion Matrix Plot
    cm = confusion_matrix(y_test, y_pred, labels=model.classes_ if hasattr(model, "classes_")else None)
    disp = ConfusionMatrixDisplay(cm)
    disp.plot()
    plt.title(f"{name} - Confusion Matrix")
    plt.show()

# ----------- MODEL COMPARISON PLOT -----------

# Convert results to DataFrame
results_df = pd.DataFrame(results).T

# Plot comparison
results_df.plot(kind='bar')
plt.title("Model Comparison")
plt.ylabel("Score")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()
