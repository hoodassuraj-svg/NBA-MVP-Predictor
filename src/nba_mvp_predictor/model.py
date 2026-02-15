from __future__ import annotations

from dataclasses import dataclass

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


FEATURE_COLUMNS = [
    "wins",
    "pts",
    "reb",
    "ast",
    "stl",
    "blk",
    "ts_pct",
    "usg_pct",
    "bpm",
    "vorp",
    "on_off",
    "all_nba",
]


@dataclass
class MVPModelArtifacts:
    model: Pipeline
    feature_columns: list[str]


def train_mvp_model(training_df: pd.DataFrame) -> MVPModelArtifacts:
    X = training_df[FEATURE_COLUMNS]
    y = training_df["mvp"]

    pipe = Pipeline(
        steps=[
            ("scale", StandardScaler()),
            ("rf", RandomForestClassifier(n_estimators=500, random_state=7, class_weight="balanced")),
        ]
    )
    pipe.fit(X, y)
    return MVPModelArtifacts(model=pipe, feature_columns=FEATURE_COLUMNS)


def score_candidates(artifacts: MVPModelArtifacts, candidate_df: pd.DataFrame) -> pd.DataFrame:
    scored = candidate_df.copy()
    scored["mvp_probability"] = artifacts.model.predict_proba(scored[artifacts.feature_columns])[:, 1]
    return scored.sort_values("mvp_probability", ascending=False)
