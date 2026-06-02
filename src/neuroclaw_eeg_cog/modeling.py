from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


@dataclass(frozen=True)
class ModelingResult:
    accuracy: float
    cv_mean: float
    cv_std: float
    confusion: np.ndarray
    report: str
    feature_importance: pd.DataFrame


def train_evaluate_classifier(features: pd.DataFrame, labels: np.ndarray, random_state: int = 42) -> ModelingResult:
    x_train, x_test, y_train, y_test = train_test_split(
        features,
        labels,
        test_size=0.25,
        stratify=labels,
        random_state=random_state,
    )

    classifier = RandomForestClassifier(
        n_estimators=300,
        max_depth=8,
        min_samples_leaf=2,
        class_weight="balanced",
        random_state=random_state,
    )
    pipeline = Pipeline([("scale", StandardScaler()), ("model", classifier)])
    pipeline.fit(x_train, y_train)

    predictions = pipeline.predict(x_test)
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=random_state)
    cv_scores = cross_val_score(pipeline, features, labels, cv=cv, scoring="accuracy")

    trained_model = pipeline.named_steps["model"]
    importance = pd.DataFrame(
        {
            "feature": features.columns,
            "importance": trained_model.feature_importances_,
        }
    ).sort_values("importance", ascending=False)

    return ModelingResult(
        accuracy=float(accuracy_score(y_test, predictions)),
        cv_mean=float(cv_scores.mean()),
        cv_std=float(cv_scores.std()),
        confusion=confusion_matrix(y_test, predictions),
        report=classification_report(
            y_test,
            predictions,
            target_names=["alert", "fatigued"],
            digits=3,
        ),
        feature_importance=importance,
    )
