# Lesson 01 — Play WAV audio

**Phase 1: Individual Technologies** · **Time:** ~30–45 minutes

## Objective

Open a local `.wav` file in Python and play it through your speakers using `soundfile` and `sounddevice`, with clean error messages and an injectable playback boundary that can be tested offline without speakers.

## Concept: Samples, sample rate, and blocking playback

Digital audio is just a sequence of numbers (**samples**) representing air pressure over time, paired with a **sample rate** (in Hz) telling the speaker how many samples to play each second (for example, `16000` Hz for speech or `44100` Hz for music).

A **WAV** file stores those samples alongside the sample rate and channel count without heavy compression, so Python can read it directly:

1. **`soundfile.read(path, dtype="float32")`** returns `(samples, sample_rate)`.
2. **`sounddevice.play(samples, sample_rate)`** starts sending those samples to the default speaker **asynchronously** in the background.
3. **`sounddevice.wait()`** blocks until playback finishes so the script does not exit before you hear anything.

Notice one design habit we introduce right away: `play_wav()` accepts optional `reader` and `player` callables. In normal use it reads with `soundfile` and plays with `sounddevice`, while tests pass tiny fakes so the entire **Lesson** stays verifiable without audio hardware. We also import `soundfile` and `sounddevice` inside those two functions so importing the module never fails on headless machines without PortAudio.

## Install

From the repository root, activate your virtual environment and install the audio packages:

### Linux / WSL (primary reference)

```bash
sudo apt-get update && sudo apt-get install -y libportaudio2 libsndfile1
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

> **Windows note:** Run commands inside WSL (as shown above) so they match the rest of the series. If you run native Windows Python instead, `pip install -r requirements.txt` bundles the needed audio binaries without `apt-get`.

## Folder layout

```text
tutorials/phase-01-individual-technologies/01-play-wav-audio/
├── README.md
├── starter/
│   └── play_wav.py      # Runnable starting point for your edits
├── solution/
│   └── play_wav.py      # Tested reference Solution
└── tests/
    └── test_play_wav.py # Offline pytest checks
```

Verify the **Starter** runs cleanly before making changes:

```bash
python tutorials/phase-01-individual-technologies/01-play-wav-audio/starter/play_wav.py sample.wav
```

You should see:

```text
Starter ready. Next, implement play_wav() to play: sample.wav
```

---

## Checkpoint 1 — Read a WAV file

Open `starter/play_wav.py` and replace the body of `read_wav_file()` with:

```python
def read_wav_file(path: Path) -> tuple[Any, int]:
    """Read audio samples and sample rate from a WAV file using soundfile."""
    import soundfile as sf

    samples, sample_rate = sf.read(path, dtype="float32")
    return samples, sample_rate
```

**Checkpoint 1 check:** Generate a 1-second 440 Hz test WAV file using only the standard library, then inspect its shape and sample rate:

```bash
python -c "import math, struct, wave; r=16000; f=wave.open('beep.wav','w'); f.setnchannels(1); f.setsampwidth(2); f.setframerate(r); f.writeframes(b''.join(struct.pack('<h', int(12000*math.sin(2*math.pi*440*i/r))) for i in range(r))); f.close()"
python -c "import sys; from pathlib import Path; sys.path.insert(0, 'tutorials/phase-01-individual-technologies/01-play-wav-audio/starter'); import play_wav; s, r = play_wav.read_wav_file(Path('beep.wav')); print(len(s), 'samples at', r, 'Hz')"
```

You should see:

```text
16000 samples at 16000 Hz
```

---

## Checkpoint 2 — Play audio samples through the speaker

Replace the body of `play_with_sounddevice()` in `starter/play_wav.py` with:

```python
def play_with_sounddevice(samples: Any, sample_rate: int) -> None:
    """Play audio samples through the default speaker using sounddevice."""
    import sounddevice as sd

    sd.play(samples, sample_rate)
    sd.wait()
```

**Checkpoint 2 check:** Run the two functions together on `beep.wav`:

```bash
python -c "import sys; from pathlib import Path; sys.path.insert(0, 'tutorials/phase-01-individual-technologies/01-play-wav-audio/starter'); import play_wav; s, r = play_wav.read_wav_file(Path('beep.wav')); play_wav.play_with_sounddevice(s, r); print('Playback finished.')"
```

You should hear a short 1-second tone followed by `Playback finished.`.

---

## Checkpoint 3 — Validate inputs and wire `play_wav()` and `main()`

Replace `play_wav()` and `main()` in `starter/play_wav.py` (adding `import sys` near the top alongside `import argparse`):

```python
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
```

**Checkpoint 3 check:** Play `beep.wav` and confirm missing files print a clear error instead of a traceback:

```bash
python tutorials/phase-01-individual-technologies/01-play-wav-audio/starter/play_wav.py beep.wav
python tutorials/phase-01-individual-technologies/01-play-wav-audio/starter/play_wav.py missing.wav
```

---

## Practical exercise

1. Add a `--repeat N` option to `main()` in your `starter/play_wav.py` that replays the WAV file `N` times.
2. Print the clip's duration in seconds (`len(samples) / sample_rate`) after playback finishes.
3. Try passing a `fake_player` from a Python one-liner so you can test your changes without playing sound out loud.

## Manual verification test

Run the reference **Solution** against a real WAV file (such as `beep.wav` created in Checkpoint 1):

```bash
python tutorials/phase-01-individual-technologies/01-play-wav-audio/solution/play_wav.py beep.wav
```

Expected result:
- You hear the 1-second 440 Hz tone play through your speakers.
- The terminal prints `Played beep.wav (16000 Hz).` and exits with status `0`.
- Passing a nonexistent path prints `Error: WAV file not found: ...` to stderr and exits with status `1`.

When you are done experimenting, delete the temporary `beep.wav` file (`rm beep.wav`).

## Automated offline tests

Run this **Lesson**'s offline test suite with `pytest`:

```bash
pytest tutorials/phase-01-individual-technologies/01-play-wav-audio/tests/test_play_wav.py
```

These tests use fake `reader` and `player` functions so they pass on any machine without speakers or PortAudio.

To run the same tests against your own `starter/play_wav.py` as you work through the **Checkpoints**, set `LESSON_TARGET=starter`:

```bash
LESSON_TARGET=starter pytest tutorials/phase-01-individual-technologies/01-play-wav-audio/tests/test_play_wav.py
```
