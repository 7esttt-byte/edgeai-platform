"""Tests for Model Optimizer"""

from edgeai.optimizer import ModelOptimizer


def test_optimizer():
    opt = ModelOptimizer()
    result = opt.optimize("model.h5")
    assert "compression_ratio" in result
