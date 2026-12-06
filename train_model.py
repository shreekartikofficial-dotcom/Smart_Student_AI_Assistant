
import random
import csv
import joblib

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# Same result every time
random.seed(42)

# Generate sample student task data
data = []

for i in range(600):
    days_left = random.randint(0, 14)
    difficulty = random.randint(1, 3)
    importance = random.randint(1, 3)
    duration = random.choice([30, 45, 60, 90, 120, 180])

    # Sample rules to create training labels
    score = (
        importance * 3
        + difficulty
        + (4 if days_left <= 1 else
           2 if days_left <= 3 else 0)
        + (1 if duration >= 120 else 0)
    )

    if score >= 12:
        priority = "High"
    elif score >= 8:
        priority = "Medium"
    else:
        priority = "Low"

    data.append([
        days_left,
        difficulty,
        importance,
        duration,
        priority
    ])

# Save dataset as CSV
with open("student_tasks.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "days_left",
        "difficulty",
        "importance",
        "duration",
        "priority"
    ])
    writer.writerows(data)

# Separate input and output
X = [row[:4] for row in data]
y = [row[4] for row in data]

# Split data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Train Decision Tree
model = DecisionTreeClassifier(
    max_depth=6,
    random_state=42
)

model.fit(X_train, y_train)

# Test model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("Model trained successfully!")
print(f"Accuracy: {accuracy * 100:.2f}%")
print(classification_report(
    y_test,
    predictions,
    zero_division=0
))

# Save trained model
joblib.dump(model, "priority_model.pkl")

print("Model saved as priority_model.pkl")
