# data_preprocessing.py
import pandas as pd
from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv("student_data.csv")

# Encode Level: Weak=0, Average=1, Strong=2
level_mapping = {"Weak":0, "Average":1, "Strong":2}
df["Level"] = df["Level"].map(level_mapping)

# Features and target
X = df[["Attendance", "Quiz", "Assignment", "Final_Exam"]]
y = df["Level"]

# Split into train and test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Data Preprocessing Done!")
print("X_train:\n", X_train)
print("y_train:\n", y_train)
