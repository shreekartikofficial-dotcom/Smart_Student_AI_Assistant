
import joblib
from datetime import date
from functools import lru_cache

DIFFICULTY = {
    "Easy": 1,
    "Medium": 2,
    "Hard": 3
}

IMPORTANCE = {
    "Low": 1,
    "Medium": 2,
    "High": 3
}


@lru_cache(maxsize=1)
def load_model():
    return joblib.load("priority_model.pkl")


def predict_priority(deadline, difficulty, importance, duration):

    # Find days remaining
    deadline_date = date.fromisoformat(str(deadline))
    days_left = (deadline_date - date.today()).days

    # Treat overdue tasks as immediately due
    days_left = max(0, days_left)

    # Convert text values into numbers
    difficulty_value = DIFFICULTY[difficulty]
    importance_value = IMPORTANCE[importance]

    # Prepare AI input
    features = [[
        days_left,
        difficulty_value,
        importance_value,
        int(duration)
    ]]

    # Predict
    model = load_model()
    prediction = model.predict(features)[0]

    return str(prediction)
