"""Tests for saved pipeline artifact and metadata (Phase 9)."""

from pathlib import Path
import numpy as np
import pandas as pd
import pytest

from src.prediction import load_model


def test_model_artifacts_exist():
    assert Path("models/model.pkl").exists()
    assert Path("models/model_metadata.json").exists()


def test_reload_pipeline_and_metadata():
    pipe, meta = load_model()
    assert meta["target_column"] == "Attack_type"
    assert len(meta["target_classes"]) == 12
    assert len(meta["input_features"]) == 82
    assert "id" not in meta["input_features"]
    assert "bwd_URG_flag_count" not in meta["input_features"]
    assert hasattr(pipe, "predict")
    assert hasattr(pipe, "predict_proba")
