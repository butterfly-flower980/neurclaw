from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from neuroclaw_eeg_cog.features import extract_bandpower_features
from neuroclaw_eeg_cog.modeling import train_evaluate_classifier
from neuroclaw_eeg_cog.simulation import EEGSimulationConfig, simulate_cognitive_state_eeg
from neuroclaw_eeg_cog.visualization import (
    save_confusion_matrix,
    save_feature_importance,
    save_feature_summary,
)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run an EEG cognitive-state decoding demo.")
    parser.add_argument("--epochs-per-class", type=int, default=90)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "outputs")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)

    config = EEGSimulationConfig(n_epochs_per_class=args.epochs_per_class, random_state=args.seed)
    epochs, labels, channels, sampling_rate = simulate_cognitive_state_eeg(config)
    features = extract_bandpower_features(epochs, channels, sampling_rate)
    result = train_evaluate_classifier(features, labels, random_state=args.seed)

    features.assign(label=labels).to_csv(args.output_dir / "synthetic_eeg_features.csv", index=False)
    result.feature_importance.to_csv(args.output_dir / "feature_importance.csv", index=False)

    save_confusion_matrix(result.confusion, args.output_dir / "confusion_matrix.png")
    save_feature_importance(result.feature_importance, args.output_dir / "feature_importance.png")
    save_feature_summary(features, labels, args.output_dir / "feature_summary.png")

    metrics = {
        "task": "binary EEG cognitive-state decoding",
        "labels": {"0": "alert", "1": "fatigued"},
        "n_epochs": int(len(labels)),
        "n_channels": int(len(channels)),
        "n_features": int(features.shape[1]),
        "holdout_accuracy": round(result.accuracy, 4),
        "cross_validation_accuracy_mean": round(result.cv_mean, 4),
        "cross_validation_accuracy_std": round(result.cv_std, 4),
        "top_10_features": result.feature_importance.head(10).to_dict(orient="records"),
        "classification_report": result.report,
    }
    (args.output_dir / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
