"""Smoke tests for the shared model directory layout and setup guide."""

from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_shared_model_subdirectories_exist() -> None:
    for subdir in ("vosk", "llm", "piper"):
        path = REPO_ROOT / "models" / subdir
        assert path.is_dir(), f"Expected shared model directory {path} to exist"


def test_model_setup_guide_exists() -> None:
    guide = REPO_ROOT / "docs" / "models.md"
    assert guide.is_file()
