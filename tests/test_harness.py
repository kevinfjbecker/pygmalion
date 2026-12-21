"""Baseline smoke tests verifying the offline pytest harness."""

import sys

import pytest


def test_python_version_meets_minimum() -> None:
    assert sys.version_info >= (3, 11)


def test_integration_marker_is_registered_and_excluded_by_default(
    pytestconfig: pytest.Config,
) -> None:
    markers = pytestconfig.getini("markers")
    assert any(marker.startswith("integration:") for marker in markers)
    assert "not integration" in pytestconfig.getoption("markexpr")
