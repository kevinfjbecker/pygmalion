"""Lesson 01 Solution — Play a WAV audio file."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any

AudioReader = Callable[[Path], tuple[Any, int]]
AudioPlayer = Callable[[Any, int], None]


def read_wav_file(path: Path) -> tuple[Any, int]:
    """Read audio samples and sample rate from a WAV file using soundfile."""
    import soundfile as sf

    samples, sample_rate = sf.read(path, dtype="float32")
    return samples, sample_rate


def play_with_sounddevice(samples: Any, sample_rate: int) -> None:
    """Play audio samples through the default speaker using sounddevice."""
    import sounddevice as sd

    sd.play(samples, sample_rate)
    sd.wait()


def play_wav(
    path: str | Path,
    *,
    reader: AudioReader = read_wav_file,
    player: AudioPlayer = play_with_sounddevice,
) -> int:
    """Open a WAV file and play it through the given audio player.

    Returns the sample rate (in Hz) of the played file.
    """
    wav_path = Path(path)
    if not wav_path.is_file():
        raise FileNotFoundError(
            f"WAV file not found: {wav_path}. "
            "Provide a path to an existing .wav file."
        )

    samples, sample_rate = reader(wav_path)
    if len(samples) == 0:
        raise ValueError(f"WAV file is empty: {wav_path}.")
    if sample_rate <= 0:
        raise ValueError(
            f"Invalid sample rate ({sample_rate} Hz) in {wav_path}."
        )

    player(samples, sample_rate)
    return sample_rate


def main(
    argv: list[str] | None = None,
    *,
    reader: AudioReader = read_wav_file,
    player: AudioPlayer = play_with_sounddevice,
) -> int:
    """CLI entry point for playing a WAV file."""
    parser = argparse.ArgumentParser(description="Play a WAV file through your speakers.")
    parser.add_argument("wav_path", help="Path to a .wav audio file")
    args = parser.parse_args(argv)

    try:
        sample_rate = play_wav(args.wav_path, reader=reader, player=player)
    except (FileNotFoundError, ValueError, RuntimeError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Played {args.wav_path} ({sample_rate} Hz).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
