import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split # type: ignore
from sklearn.linear_model import LogisticRegression # type: ignore
from sklearn.metrics import classification_report, accuracy_score # type: ignore
from sklearn.metrics import confusion_matrix # type: ignore
from sklearn.metrics import classification_report # type: ignore

# Load dataset
df = pd.read_csv("data/segments.csv")

# Feature and label
X = df[['value']]
y = df['anomaly']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = LogisticRegression()

# Train model
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation
print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

# Plot predicted anomalies
df['predicted_anomaly'] = model.predict(X)

normal = df[df['predicted_anomaly'] == 0]
anomaly = df[df['predicted_anomaly'] == 1]

cm = confusion_matrix(y_test, y_pred)
print("Confusion Matrix:")
print(cm)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

plt.figure()
plt.scatter(normal.index, normal['value'], label="Normal")
plt.scatter(anomaly.index, anomaly['value'], label="Predicted Anomaly")
plt.xlabel("Index")
plt.ylabel("Telemetry Value")
plt.title("Logistic Regression Anomaly Detection")
plt.legend()
plt.show()
