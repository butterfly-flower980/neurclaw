from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def save_confusion_matrix(confusion: np.ndarray, output_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(5.2, 4.4), dpi=160)
    image = ax.imshow(confusion, cmap="Blues")
    ax.set_xticks([0, 1], labels=["Alert", "Fatigued"])
    ax.set_yticks([0, 1], labels=["Alert", "Fatigued"])
    ax.set_xlabel("Predicted label")
    ax.set_ylabel("True label")
    ax.set_title("EEG Cognitive State Classification")

    for row in range(confusion.shape[0]):
        for col in range(confusion.shape[1]):
            ax.text(col, row, str(confusion[row, col]), ha="center", va="center", color="#172033")

    fig.colorbar(image, ax=ax, fraction=0.046, pad=0.04)
    fig.tight_layout()
    fig.savefig(output_path)
    plt.close(fig)


def save_feature_importance(importance: pd.DataFrame, output_path: Path, top_n: int = 14) -> None:
    top = importance.head(top_n).sort_values("importance", ascending=True)
    fig, ax = plt.subplots(figsize=(7.2, 5.0), dpi=160)
    ax.barh(top["feature"], top["importance"], color="#2f6f73")
    ax.set_xlabel("Random forest importance")
    ax.set_title("Top EEG Bandpower Features")
    ax.grid(axis="x", alpha=0.25)
    fig.tight_layout()
    fig.savefig(output_path)
    plt.close(fig)


def save_feature_summary(features: pd.DataFrame, labels: np.ndarray, output_path: Path) -> None:
    summary = pd.DataFrame(
        {
            "fatigue_ratio": features["fatigue_ratio"],
            "global_beta": features["global_beta"],
            "label": np.where(labels == 1, "Fatigued", "Alert"),
        }
    )

    fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.8), dpi=160)
    for ax, column, title in zip(
        axes,
        ["fatigue_ratio", "global_beta"],
        ["Theta+Alpha / Beta Ratio", "Global Beta Relative Power"],
    ):
        groups = [summary.loc[summary["label"] == name, column] for name in ["Alert", "Fatigued"]]
        ax.boxplot(groups, labels=["Alert", "Fatigued"], patch_artist=True)
        ax.set_title(title)
        ax.grid(axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(output_path)
    plt.close(fig)
