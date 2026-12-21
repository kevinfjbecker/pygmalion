"""Baseline smoke tests verifying the offline pytest harness."""

import sys

import pytest


def test_python_version_meets_minimum() -> None:
    assert sys.version_info >= (3, 11)


@pytest.mark.integration
def test_integration_marker_excluded_by_default() -> None:
    pytest.fail("Integration tests must not run in the default offline pytest run.")
