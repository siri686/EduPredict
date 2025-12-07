# train_model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
import joblib

# Load dataset
df = pd.read_csv("student_data.csv")

# Encode Level
level_mapping = {"Weak":0, "Average":1, "Strong":2}
df["Level"] = df["Level"].map(level_mapping)

# Features and target
X = df[["Attendance", "Quiz", "Assignment", "Final_Exam"]]
y = df["Level"]

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = DecisionTreeClassifier()
model.fit(X_train, y_train)

# Test accuracy
y_pred = model.predict(X_test)
print("Model Accuracy:", accuracy_score(y_test, y_pred))

# Save model
joblib.dump(model, "student_model.pkl")
print("Model Saved as student_model.pkl")
