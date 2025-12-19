import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# Load dataset
df = pd.read_csv("traffic_data.csv")

# Encode Label
df['Label'] = df['Label'].map({'BENIGN': 0, 'ATTACK': 1})

# Convert Protocol to numbers
df['Protocol'] = df['Protocol'].map({'TCP': 0, 'UDP': 1})

# Split features and target
X = df.drop('Label', axis=1)
y = df['Label']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)
print("Model Accuracy:", accuracy * 100, "%")

# Save model
joblib.dump(model, "network_traffic_model.pkl")

print("✅ Model trained and saved successfully")
