# Shared Model Setup Guide

All **Lessons** and the final **Chatbot** share one local `models/` directory at the repository root so you only download each model once. Downloaded model weights are git-ignored; only the empty subdirectory layout is tracked.

Target baseline: **CPU-only laptop with 8 GB RAM**, Linux as the primary reference OS (with Windows PowerShell callouts).

## Directory Layout

```text
models/
├── vosk/
│   └── vosk-model-small-en-us-0.15/   # Offline speech-to-text (STT)
├── llm/
│   └── qwen2.5-1.5b-instruct-q4_k_m.gguf   # Local LLM for llama-server
└── piper/
    ├── en_US-lessac-medium.onnx       # Offline text-to-speech (TTS) voice
    └── en_US-lessac-medium.onnx.json  # Matching voice metadata (required)
```

Total disk space for the recommended set: **~1.2 GB**.

## Recommended Models

| Component | Recommended Model | Format / Size | Where to Place | Notes |
| --- | --- | --- | --- | --- |
| Speech-to-text (Vosk) | `vosk-model-small-en-us-0.15` | Directory, ~40 MB | `models/vosk/vosk-model-small-en-us-0.15/` | Fast continuous CPU recognition; English. |
| Language model (`llama-server`) | `Qwen2.5-1.5B-Instruct` (`Q4_K_M`) | GGUF, ~1.0–1.3 GB | `models/llm/` | Good balance of reply quality and speed on 8 GB RAM. |
| Text-to-speech (Piper) | `en_US-lessac-medium` | `.onnx` + `.onnx.json`, ~63 MB | `models/piper/` | Natural English voice with low CPU usage. |

**RAM / speed alternatives for the LLM:**

- **Lighter (`~0.4–0.6 GB` file):** `Qwen2.5-0.5B-Instruct` (`Q4_K_M`) if replies feel slow or memory is very tight.
- **More capable (`~2.0–2.5 GB` file):** `Qwen2.5-3B-Instruct` (`Q4_K_M`) if you have spare RAM and CPU headroom.

File sizes above are disk sizes; expect additional runtime RAM overhead (KV cache + OS + Vosk/Piper).

## 1. Speech-to-Text: Vosk

Download `vosk-model-small-en-us-0.15.zip` from the official Vosk models page:
<https://alphacephei.com/vosk/models>

**Linux:**

```bash
curl -LO https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip
unzip vosk-model-small-en-us-0.15.zip -d models/vosk/
rm vosk-model-small-en-us-0.15.zip
```

> **Windows (PowerShell):**
> ```powershell
> Invoke-WebRequest -Uri "https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip" -OutFile "vosk.zip"
> Expand-Archive -Path "vosk.zip" -DestinationPath "models\vosk"
> Remove-Item "vosk.zip"
> ```

Confirm there is no extra nested folder: `models/vosk/vosk-model-small-en-us-0.15/conf/` should exist directly inside that directory.

## 2. Text-to-Speech: Piper

Download **both** the `.onnx` voice file and its matching `.onnx.json` config file for `en_US-lessac-medium` from the official Piper voices repository on Hugging Face (`rhasspy/piper-voices`, under `en/en_US/lessac/medium/`):
<https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/lessac/medium>

**Linux:**

```bash
curl -L -o models/piper/en_US-lessac-medium.onnx \
  "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx"
curl -L -o models/piper/en_US-lessac-medium.onnx.json \
  "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx.json"
```

> **Windows (PowerShell):**
> ```powershell
> Invoke-WebRequest -Uri "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx" -OutFile "models\piper\en_US-lessac-medium.onnx"
> Invoke-WebRequest -Uri "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx.json" -OutFile "models\piper\en_US-lessac-medium.onnx.json"
> ```

If synthesis feels slow on an older CPU, download a `low` quality voice (for example `en_US-lessac-low`) into `models/piper/` instead.

## 3. Language Model: `llama-server` + GGUF

Pygmalion talks to `llama.cpp` over HTTP via `llama-server` rather than compiled Python bindings (see [ADR 0001](adr/0001-llama-server-over-python-bindings.md)).

### Install `llama-server`

Download a prebuilt CPU release archive for your OS from the official `llama.cpp` releases page:
<https://github.com/ggml-org/llama.cpp/releases>

- **Linux:** Download the matching `llama-*-bin-ubuntu-x64.tar.gz` (or your architecture), extract it, and place the binary directory on your `PATH` (or note the path to `llama-server`).
- **Windows:** Download the matching `llama-*-bin-win-cpu-x64.zip`, extract it, and run `llama-server.exe` from that folder (or add it to your `PATH`).

### Download the Quantized GGUF Model

Download a pre-quantized `Q4_K_M` GGUF file for `Qwen2.5-1.5B-Instruct` from Hugging Face (for example `Qwen/Qwen2.5-1.5B-Instruct-GGUF`):
<https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF>

**Linux:**

```bash
curl -L -o models/llm/qwen2.5-1.5b-instruct-q4_k_m.gguf \
  "https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/main/qwen2.5-1.5b-instruct-q4_k_m.gguf"
```

> **Windows (PowerShell):**
> ```powershell
> Invoke-WebRequest -Uri "https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/resolve/main/qwen2.5-1.5b-instruct-q4_k_m.gguf" -OutFile "models\llm\qwen2.5-1.5b-instruct-q4_k_m.gguf"
> ```

### Start `llama-server` Locally

Run `llama-server` in its own terminal before starting LLM **Lessons** or the **Chatbot**:

**Linux:**

```bash
llama-server \
  -m models/llm/qwen2.5-1.5b-instruct-q4_k_m.gguf \
  --host 127.0.0.1 \
  --port 8080 \
  -c 2048
```

> **Windows (PowerShell):**
> ```powershell
> llama-server.exe -m models\llm\qwen2.5-1.5b-instruct-q4_k_m.gguf --host 127.0.0.1 --port 8080 -c 2048
> ```

`-c 2048` caps the context window to keep RAM usage comfortable on an 8 GB machine. Binding to `127.0.0.1` ensures the server is reachable only from your computer.

## 4. Offline Verification

After downloading, you can verify everything with **no internet connection** (turn off Wi-Fi or unplug Ethernet if you want to be sure).

### Check Files Are Present

**Linux:**

```bash
ls -lh models/vosk/vosk-model-small-en-us-0.15/conf/
ls -lh models/llm/*.gguf
ls -lh models/piper/
```

> **Windows (PowerShell):**
> ```powershell
> Get-ChildItem models\vosk\vosk-model-small-en-us-0.15\conf
> Get-ChildItem models\llm\*.gguf
> Get-ChildItem models\piper
> ```

Confirm:
- `models/vosk/vosk-model-small-en-us-0.15/conf/` exists and is non-empty.
- `models/llm/` contains your `.gguf` file (~1.0–1.3 GB for `Qwen2.5-1.5B-Instruct` `Q4_K_M`).
- `models/piper/` contains **both** `en_US-lessac-medium.onnx` and `en_US-lessac-medium.onnx.json`.

### Check Vosk and Piper Load in Python

With your virtual environment active (with `requirements.txt` installed, including `vosk` and `piper-tts`):

```bash
python -c "from vosk import Model; Model('models/vosk/vosk-model-small-en-us-0.15'); print('Vosk OK')"
python -c "from piper import PiperVoice; PiperVoice.load('models/piper/en_US-lessac-medium.onnx'); print('Piper OK')"
```

### Check `llama-server` Responds Locally

With `llama-server` running on `127.0.0.1:8080`:

**Linux:**

```bash
curl -s http://127.0.0.1:8080/health
curl -s http://127.0.0.1:8080/v1/models
```

> **Windows (PowerShell):**
> ```powershell
> Invoke-RestMethod http://127.0.0.1:8080/health
> Invoke-RestMethod http://127.0.0.1:8080/v1/models
> ```

`/health` should report `{"status":"ok"}` and `/v1/models` should list your loaded GGUF model.
