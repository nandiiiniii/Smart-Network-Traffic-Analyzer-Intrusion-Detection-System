from pathlib import Path
from uuid import uuid4

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sqlalchemy.ext.asyncio import AsyncSession

from backend.config.settings import get_settings
from backend.repositories.generic import PredictionRepository
from backend.schemas.prediction import PredictionRead, PredictionRequest, TrainingResult
from backend.websocket.manager import websocket_manager

settings = get_settings()


class MLDetectionService:
    feature_names = [
        "packet_length",
        "payload_size",
        "ttl",
        "destination_port",
        "bytes_per_flow",
        "packets_per_flow",
        "flow_duration",
    ]

    def __init__(self, session: AsyncSession) -> None:
        self.predictions = PredictionRepository(session)

    def _model_path(self) -> Path:
        path = Path(settings.ml_model_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        return path

    def _load_model(self):
        path = self._model_path()
        if path.exists():
            return joblib.load(path)
        return None

    async def predict(self, request: PredictionRequest) -> PredictionRead:
        features = {name: float(request.features.get(name, 0.0)) for name in self.feature_names}
        model = self._load_model()
        vector = np.array([[features[name] for name in self.feature_names]])
        if model is None:
            anomaly_model = IsolationForest(contamination=0.05, random_state=42)
            anomaly_model.fit(np.vstack([vector, np.zeros_like(vector), np.ones_like(vector) * 100]))
            raw_label = anomaly_model.predict(vector)[0]
            label = "attack" if raw_label == -1 else "benign"
            confidence = 0.65
            model_name = "isolation_forest_bootstrap"
            version = "bootstrap"
        else:
anomaly_model.fit(
                np.vstack([vector, np.zeros_like(vector), np.ones_like(vector) * 100])
            )            index = int(np.argmax(probabilities))
            label = str(model.classes_[index])
            confidence = float(probabilities[index])
            model_name = "random_forest"
            version = "1.0"
        prediction = await self.predictions.create(
            {
                "packet_id": request.packet_id,
                "model_name": model_name,
                "model_version": version,
                "label": label,
                "confidence": confidence,
                "features": features,
            }
        )
        result = PredictionRead.model_validate(prediction)
        await websocket_manager.broadcast("prediction", result.model_dump(mode="json"))
        return result

    def train_from_csv(self, dataset_path: str, target_column: str = "Label") -> TrainingResult:
        data = pd.read_csv(dataset_path)
        data = data.replace([np.inf, -np.inf], np.nan).dropna()
        if target_column not in data.columns:
            raise ValueError(f"Target column '{target_column}' not found")
        y = data[target_column].astype(str)
        x = pd.get_dummies(data.drop(columns=[target_column])).select_dtypes(include=[np.number])
x_train, x_test, y_train, y_test = train_test_split(
            x, y, test_size=0.2, random_state=42, stratify=y
        )        model = Pipeline(
            [
                ("scaler", StandardScaler(with_mean=False)),
(
                    "classifier",
                    RandomForestClassifier(n_estimators=150, random_state=42, n_jobs=-1),
                ),            ]
        )
        model.fit(x_train, y_train)
        predictions = model.predict(x_test)
        metrics: dict[str, float | list] = {
            "accuracy": float(accuracy_score(y_test, predictions)),
 "precision": float(
                precision_score(y_test, predictions, average="weighted", zero_division=0)
            ),            "recall": float(recall_score(y_test, predictions, average="weighted", zero_division=0)),
            "f1": float(f1_score(y_test, predictions, average="weighted", zero_division=0)),
            "confusion_matrix": confusion_matrix(y_test, predictions).tolist(),
        }
        if len(set(y_test)) == 2:
            metrics["roc_auc"] = float(roc_auc_score(y_test, model.predict_proba(x_test)[:, 1]))
        path = self._model_path()
        joblib.dump(model, path)
        return TrainingResult(
            model_name="random_forest",
            model_version=str(uuid4()),
            metrics=metrics,
            saved_path=str(path),
        )
