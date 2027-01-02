"""Train the model, record metrics and save the pipeline."""
import json
from datetime import datetime, timezone
from pathlib import Path

import joblib
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).parent
NUM = ['Age', 'Fare', 'SibSp', 'Parch']
CAT = ['Sex', 'Embarked', 'Pclass']


def build(C=1.0):
    prep = ColumnTransformer([
        ('num', make_pipeline(SimpleImputer(strategy='median'), StandardScaler()), NUM),
        ('cat', make_pipeline(SimpleImputer(strategy='most_frequent'), OneHotEncoder(handle_unknown='ignore')), CAT),
    ])
    return Pipeline([('prep', prep), ('model', LogisticRegression(C=C, max_iter=1000))])


def main():
    df = pd.read_csv(ROOT / 'data' / 'titanic.csv')
    X_train, X_test, y_train, y_test = train_test_split(
        df[NUM + CAT], df['Survived'], test_size=0.2, stratify=df['Survived'], random_state=42)
    model = build()
    cv = cross_val_score(model, X_train, y_train, cv=5).mean()
    model.fit(X_train, y_train)
    metrics = {
        'cv_accuracy': round(float(cv), 4),
        'test_accuracy': round(float(model.score(X_test, y_test)), 4),
        'sklearn': sklearn.__version__,
        'trained_at': datetime.now(timezone.utc).isoformat(timespec='seconds'),
    }
    (ROOT / 'models').mkdir(exist_ok=True)
    joblib.dump(model, ROOT / 'models' / 'model.joblib')
    with open(ROOT / 'models' / 'runs.jsonl', 'a') as f:  # simple experiment log
        f.write(json.dumps(metrics) + '\n')
    print(metrics)
    return metrics


if __name__ == '__main__':
    main()
