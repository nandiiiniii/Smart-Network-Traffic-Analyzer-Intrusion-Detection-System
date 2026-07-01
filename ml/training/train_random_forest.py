from __future__ import annotations

import argparse
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def train(dataset: Path, target: str, output: Path) -> dict[str, float]:
    frame = pd.read_csv(dataset).replace([np.inf, -np.inf], np.nan).dropna()
    labels = frame[target].astype(str)
    features = pd.get_dummies(frame.drop(columns=[target])).select_dtypes(include=[np.number])
    x_train, x_test, y_train, y_test = train_test_split(
        features, labels, test_size=0.2, random_state=42, stratify=labels
    )
    pipeline = Pipeline(
        [
            ("scaler", StandardScaler(with_mean=False)),
            ("classifier", RandomForestClassifier(n_estimators=200, random_state=42, n_jobs=-1)),
        ]
    )
    pipeline.fit(x_train, y_train)
    predictions = pipeline.predict(x_test)
    output.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipeline, output)
    return {
        "accuracy": float(accuracy_score(y_test, predictions)),
        "precision": float(precision_score(y_test, predictions, average="weighted", zero_division=0)),
        "recall": float(recall_score(y_test, predictions, average="weighted", zero_division=0)),
        "f1": float(f1_score(y_test, predictions, average="weighted", zero_division=0)),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Train SNTA-IDS Random Forest model")
    parser.add_argument("--dataset", required=True, type=Path)
    parser.add_argument("--target", default="Label")
    parser.add_argument("--output", default=Path("ml/saved_models/random_forest.joblib"), type=Path)
    args = parser.parse_args()
    print(train(args.dataset, args.target, args.output))


if __name__ == "__main__":
    main()
