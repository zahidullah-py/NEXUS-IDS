"""Tests for input validation and prediction behavior (Phase 9)."""

import numpy as np
import pandas as pd
import pytest

from src.prediction import load_model, predict_records


@pytest.fixture(scope="module")
def sample_data():
    pipe, meta = load_model()
    df_raw = pd.read_csv("data/raw/RT_IoT2022_raw.csv", nrows=10)
    X_sample = df_raw[meta["input_features"]].copy()
    return pipe, meta, X_sample


def test_single_and_batch_prediction(sample_data):
    pipe, meta, X_sample = sample_data
    res_single = predict_records(pipe, X_sample.iloc[[0]], meta)
    assert len(res_single) == 1
    assert res_single["predicted_attack_type"].iloc[0] in meta["target_classes"]
    assert 0.0 <= res_single["confidence"].iloc[0] <= 1.0

    res_batch = predict_records(pipe, X_sample, meta)
    assert len(res_batch) == 10
    probs = pipe.predict_proba(X_sample)
    assert np.allclose(probs.sum(axis=1), 1.0)


def test_reordered_and_extra_columns(sample_data):
    pipe, meta, X_sample = sample_data
    res_orig = predict_records(pipe, X_sample.iloc[[0]], meta)
    reordered = X_sample.iloc[[0]][list(reversed(meta["input_features"]))].copy()
    reordered["unexpected_extra_col"] = 999
    res_reordered = predict_records(pipe, reordered, meta)
    assert res_orig["predicted_attack_type"].iloc[0] == res_reordered["predicted_attack_type"].iloc[0]


def test_missing_required_column_raises(sample_data):
    pipe, meta, X_sample = sample_data
    bad = X_sample.iloc[[0]].drop(columns=["flow_duration"])
    with pytest.raises(ValueError, match="Missing required columns"):
        predict_records(pipe, bad, meta)


def test_empty_input_raises(sample_data):
    pipe, meta, X_sample = sample_data
    with pytest.raises(ValueError, match="empty"):
        predict_records(pipe, X_sample.iloc[0:0], meta)


def test_invalid_numeric_type_raises(sample_data):
    pipe, meta, X_sample = sample_data
    bad = X_sample.iloc[[0]].copy()
    bad["flow_duration"] = "not_a_number"
    with pytest.raises(ValueError, match="non-numeric"):
        predict_records(pipe, bad, meta)


def test_missing_values_and_unknown_category_handled(sample_data):
    pipe, meta, X_sample = sample_data
    row = X_sample.iloc[[0]].copy()
    row["flow_duration"] = np.nan
    row["proto"] = "unknown_proto_xyz"
    row["service"] = "unknown_svc_xyz"
    res = predict_records(pipe, row, meta)
    assert len(res) == 1
    assert res["predicted_attack_type"].iloc[0] in meta["target_classes"]
