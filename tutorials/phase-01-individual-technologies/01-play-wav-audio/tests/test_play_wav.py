"""Offline tests for Lesson 01 — Play WAV audio."""

from __future__ import annotations

import importlib.util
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


def test_starter_compiles_and_imports_cleanly() -> None:
    assert STARTER_FILE.is_file(), f"Missing starter file: {STARTER_FILE}"
    py_compile.compile(str(STARTER_FILE), doraise=True)
    module = _load_module("lesson01_starter_play_wav", STARTER_FILE)
    assert callable(module.main)


def test_solution_plays_wav_via_injected_player(tmp_path: Path) -> None:
    wav_path = tmp_path / "sample.wav"
    wav_path.write_bytes(b"placeholder")

    expected_samples = [0.0, 0.25, -0.25, 0.0]
    expected_rate = 16000
    played: list[tuple[Any, int]] = []

    def fake_reader(path: Path) -> tuple[Any, int]:
        assert path == wav_path
        return expected_samples, expected_rate

    def fake_player(samples: Any, sample_rate: int) -> None:
        played.append((samples, sample_rate))

    solution = _load_module("lesson01_solution_play_wav", SOLUTION_FILE)
    returned_rate = solution.play_wav(
        wav_path,
        reader=fake_reader,
        player=fake_player,
    )

    assert returned_rate == expected_rate
    assert played == [(expected_samples, expected_rate)]


def test_solution_raises_clear_error_for_missing_file(tmp_path: Path) -> None:
    missing = tmp_path / "does_not_exist.wav"
    solution = _load_module("lesson01_solution_play_wav", SOLUTION_FILE)

    with pytest.raises(FileNotFoundError, match="WAV file not found"):
        solution.play_wav(
            missing,
            reader=lambda _: ([0.0], 16000),
            player=lambda *_: None,
        )


def test_solution_raises_clear_error_for_empty_wav(tmp_path: Path) -> None:
    wav_path = tmp_path / "empty.wav"
    wav_path.write_bytes(b"placeholder")
    solution = _load_module("lesson01_solution_play_wav", SOLUTION_FILE)

    with pytest.raises(ValueError, match="empty"):
        solution.play_wav(
            wav_path,
            reader=lambda _: ([], 16000),
            player=lambda *_: None,
        )


def test_solution_raises_clear_error_for_invalid_sample_rate(tmp_path: Path) -> None:
    wav_path = tmp_path / "bad_rate.wav"
    wav_path.write_bytes(b"placeholder")
    solution = _load_module("lesson01_solution_play_wav", SOLUTION_FILE)

    with pytest.raises(ValueError, match="Invalid sample rate"):
        solution.play_wav(
            wav_path,
            reader=lambda _: ([0.0, 0.1], 0),
            player=lambda *_: None,
        )


def test_solution_main_reports_missing_file_without_traceback(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    missing = tmp_path / "missing.wav"
    solution = _load_module("lesson01_solution_play_wav", SOLUTION_FILE)

    exit_code = solution.main([str(missing)])
    captured = capsys.readouterr()

    assert exit_code == 1
    assert "WAV file not found" in captured.err


def test_solution_main_plays_file_with_injected_fakes(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    wav_path = tmp_path / "hello.wav"
    wav_path.write_bytes(b"placeholder")
    played: list[tuple[Any, int]] = []
    solution = _load_module("lesson01_solution_play_wav", SOLUTION_FILE)

    exit_code = solution.main(
        [str(wav_path)],
        reader=lambda _: ([0.0, 0.5], 22050),
        player=lambda samples, rate: played.append((samples, rate)),
    )
    captured = capsys.readouterr()

    assert exit_code == 0
    assert played == [([0.0, 0.5], 22050)]
    assert "22050 Hz" in captured.out
