"""Lesson 01 Starter — Play a WAV audio file.

Follow the Checkpoints in README.md to complete read_wav_file(),
play_with_sounddevice(), and play_wav().
"""

from __future__ import annotations

import argparse
from collections.abc import Callable
from pathlib import Path
from typing import Any

AudioReader = Callable[[Path], tuple[Any, int]]
AudioPlayer = Callable[[Any, int], None]


def read_wav_file(path: Path) -> tuple[Any, int]:
    """Read audio samples and sample rate from a WAV file."""
    raise NotImplementedError("TODO (Checkpoint 1): read the WAV file with soundfile.")


def play_with_sounddevice(samples: Any, sample_rate: int) -> None:
    """Play audio samples through the default speaker."""
    raise NotImplementedError("TODO (Checkpoint 2): play samples with sounddevice.")


def play_wav(
    path: str | Path,
    *,
    reader: AudioReader = read_wav_file,
    player: AudioPlayer = play_with_sounddevice,
) -> int:
    """Open a WAV file and play it through the given audio player."""
    raise NotImplementedError("TODO (Checkpoint 3): validate inputs and call reader/player.")


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for Lesson 01."""
    parser = argparse.ArgumentParser(description="Play a WAV file through your speakers.")
    parser.add_argument("wav_path", help="Path to a .wav audio file")
    args = parser.parse_args(argv)

    print(f"Starter ready. Next, implement play_wav() to play: {args.wav_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
