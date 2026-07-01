from pathlib import Path

import pandas as pd

from ml.training.train_random_forest import train


def test_training_smoke(tmp_path: Path) -> None:
    dataset = tmp_path / "sample.csv"
    pd.DataFrame(
        {
            "packet_length": [100, 120, 110, 130, 140, 900, 950, 920, 980, 990],
            "payload_size": [20, 25, 18, 30, 28, 800, 850, 820, 870, 890],
            "Label": ["BENIGN", "BENIGN", "BENIGN", "BENIGN", "BENIGN", "ATTACK", "ATTACK", "ATTACK", "ATTACK", "ATTACK"],
        }
    ).to_csv(dataset, index=False)

    metrics = train(dataset, "Label", tmp_path / "model.joblib")

    assert metrics["accuracy"] >= 0
