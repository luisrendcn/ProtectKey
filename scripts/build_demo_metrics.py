"""Generate public demo metrics from the bundled model and UNSW-NB15 test set."""

import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import confusion_matrix


ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "modelo_proteckey_lightgbm.joblib"
DATA_PATH = ROOT / "data" / "UNSW_NB15_testing-set.csv"
OUTPUT_PATH = ROOT / "frontend" / "public" / "demo" / "metrics.json"


def main():
    model = joblib.load(MODEL_PATH)
    data = pd.read_csv(DATA_PATH)
    columns = list(model.named_steps["preprocesamiento"].feature_names_in_)
    y_true = data["label"].astype(int).to_numpy()
    scores = model.predict_proba(data[columns])[:, 1]

    rows = []
    for step in range(5, 96, 5):
        threshold = step / 100
        predictions = (scores >= threshold).astype(int)
        tn, fp, fn, tp = confusion_matrix(
            y_true, predictions, labels=[0, 1]
        ).ravel()
        precision = tp / (tp + fp) if tp + fp else 0
        recall = tp / (tp + fn) if tp + fn else 0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
        rows.append(
            {
                "threshold": threshold,
                "tn": int(tn),
                "fp": int(fp),
                "fn": int(fn),
                "tp": int(tp),
                "precision": precision,
                "recall": recall,
                "f1": f1,
                "fpr": fp / (fp + tn) if fp + tn else 0,
                "fnr": fn / (fn + tp) if fn + tp else 0,
            }
        )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(
        json.dumps(
            {
                "dataset": "UNSW-NB15 testing set",
                "records": len(y_true),
                "model": MODEL_PATH.name,
                "positive_label": "Potencialmente malicioso",
                "thresholds": rows,
            },
            ensure_ascii=False,
            indent=2,
        ),
        encoding="utf-8",
    )
    print(json.dumps(rows[9], indent=2))


if __name__ == "__main__":
    main()
