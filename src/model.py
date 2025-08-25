import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import os

MODEL_PATH = "models/baseline_model.pkl"

def train_and_save(df):
    X = df[["betway_home_prob", "betway_draw_prob", "betway_away_prob"]]
    y = df["y"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    clf = LogisticRegression(max_iter=1000, multi_class="multinomial")
    clf.fit(X_train, y_train)

    os.makedirs("models", exist_ok=True)
    joblib.dump(clf, MODEL_PATH)
    return clf, X_test, y_test

def load_model():
    return joblib.load(MODEL_PATH)
