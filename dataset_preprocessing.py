from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pandas as pd
import pickle

# Read CSV
df = pd.read_csv("data/student_data.csv")

# Clean column names
df.columns = df.columns.str.strip().str.lower()

# Features and target
X = df[['attendance', 'quiz', 'assignment', 'final_exam']]
y = df['level']

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Print accuracy
print("Accuracy:", model.score(X_test, y_test))

# Save the model
pickle.dump(model, open("student_model.pkl", "wb"))
