import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'processes.csv')
MODEL_OUT = os.path.join(os.path.dirname(__file__), '..', 'backend', 'model.pkl')

# This script assumes `processes.csv` has columns: arrival,burst,priority
if __name__ == '__main__':
    if not os.path.exists(DATA_PATH):
        print('Data file not found:', DATA_PATH)
        print('Create a CSV with header: arrival,burst,priority')
        raise SystemExit(1)
    df = pd.read_csv(DATA_PATH)
    X = df[['arrival', 'burst']]
    y = df['priority']
    X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    print('Train score:', clf.score(X_train, y_train))
    print('Val score:', clf.score(X_val, y_val))
    os.makedirs(os.path.dirname(MODEL_OUT), exist_ok=True)
    joblib.dump(clf, MODEL_OUT)
    print('Saved model to', MODEL_OUT)
