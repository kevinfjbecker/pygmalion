"""Offline tests for Lesson 01 — Play WAV audio.

By default these tests verify ``solution/play_wav.py``. To run them against
your own ``starter/play_wav.py`` implementation, set ``LESSON_TARGET=starter``:

    LESSON_TARGET=starter pytest tutorials/phase-01-individual-technologies/01-play-wav-audio/tests/test_play_wav.py
"""

from __future__ import annotations

import importlib.util
import os
import py_compile
from pathlib import Path
from types import ModuleType
from typing import Any

import pytest

LESSON_DIR = Path(__file__).resolve().parent.parent
STARTER_FILE = LESSON_DIR / "starter" / "play_wav.py"
SOLUTION_FILE = LESSON_DIR / "solution" / "play_wav.py"


def _load_module(name: str, path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _make_placeholder_wav(tmp_path: Path, name: str = "sample.wav") -> Path:
    wav_path = tmp_path / name
    wav_path.write_bytes(b"placeholder")
    return wav_path


@pytest.fixture(scope="module")
def target_module() -> ModuleType:
    target = os.environ.get("LESSON_TARGET", "solution").strip().lower()
    if target == "starter":
        return _load_module("lesson01_starter_target", STARTER_FILE)
    if target == "solution":
        return _load_module("lesson01_solution_target", SOLUTION_FILE)
    raise ValueError(
        f"Unknown LESSON_TARGET={target!r}. Expected 'solution' or 'starter'."
    )


def test_starter_compiles_and_imports_cleanly() -> None:
    assert STARTER_FILE.is_file(), f"Missing starter file: {STARTER_FILE}"
    py_compile.compile(str(STARTER_FILE), doraise=True)
    module = _load_module("lesson01_starter_play_wav", STARTER_FILE)
    assert callable(module.main)


def test_play_wav_via_injected_player(
    tmp_path: Path,
    target_module: ModuleType,
) -> None:
    wav_path = _make_placeholder_wav(tmp_path)

    expected_samples = [0.0, 0.25, -0.25, 0.0]
    expected_rate = 16000
    played: list[tuple[Any, int]] = []

    def fake_reader(path: Path) -> tuple[Any, int]:
        assert path == wav_path
        return expected_samples, expected_rate

    def fake_player(samples: Any, sample_rate: int) -> None:
        played.append((samples, sample_rate))

    returned_rate = target_module.play_wav(
        wav_path,
        reader=fake_reader,
        player=fake_player,
    )

    assert returned_rate == expected_rate
    assert played == [(expected_samples, expected_rate)]


def test_raises_clear_error_for_missing_file(
    tmp_path: Path,
    target_module: ModuleType,
) -> None:
    missing = tmp_path / "does_not_exist.wav"

    with pytest.raises(FileNotFoundError, match="WAV file not found"):
        target_module.play_wav(
            missing,
            reader=lambda _: ([0.0], 16000),
            player=lambda *_: None,
        )


def test_raises_clear_error_for_empty_wav(
    tmp_path: Path,
    target_module: ModuleType,
) -> None:
    wav_path = _make_placeholder_wav(tmp_path, "empty.wav")

    with pytest.raises(ValueError, match="empty"):
        target_module.play_wav(
            wav_path,
            reader=lambda _: ([], 16000),
            player=lambda *_: None,
        )


def test_raises_clear_error_for_invalid_sample_rate(
    tmp_path: Path,
    target_module: ModuleType,
) -> None:
    wav_path = _make_placeholder_wav(tmp_path, "bad_rate.wav")

    with pytest.raises(ValueError, match="Invalid sample rate"):
        target_module.play_wav(
            wav_path,
            reader=lambda _: ([0.0, 0.1], 0),
            player=lambda *_: None,
        )


def test_main_reports_missing_file_without_traceback(
    tmp_path: Path,
    target_module: ModuleType,
    capsys: pytest.CaptureFixture[str],
) -> None:
    missing = tmp_path / "missing.wav"

    exit_code = target_module.main([str(missing)])
    captured = capsys.readouterr()

    assert exit_code == 1
    assert "WAV file not found" in captured.err


def test_main_plays_file_with_injected_fakes(
    tmp_path: Path,
    target_module: ModuleType,
    capsys: pytest.CaptureFixture[str],
) -> None:
    wav_path = _make_placeholder_wav(tmp_path, "hello.wav")
    played: list[tuple[Any, int]] = []

    exit_code = target_module.main(
        [str(wav_path)],
        reader=lambda _: ([0.0, 0.5], 22050),
        player=lambda samples, rate: played.append((samples, rate)),
    )
    captured = capsys.readouterr()

    assert exit_code == 0
    assert played == [([0.0, 0.5], 22050)]
    assert "22050 Hz" in captured.out
