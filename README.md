# Ollama Servo Agent

Control a servo on a Raspberry Pi by chatting with a local LLM running on your PC.

```
PC: chat -> Ollama (tool call) -> HTTP -> Pi: FastAPI -> SG90 servo
```

## Hardware

- Raspberry Pi 5
- SG90 servo
- External 5 V supply for the servo
- PC that can run `qwen3:8b` (tested target: RTX 4060)

## Wiring

| SG90 wire | Connect to |
|---|---|
| Orange (signal) | GPIO 18 (physical pin 12) |
| Red (power) | External 5 V + |
| Brown (ground) | External supply ground **and** Pi pin 6 |

## Pi setup

```bash
sudo apt update && sudo apt install python3-gpiozero python3-lgpio
cd pi
python3 -m venv --system-site-packages venv
source venv/bin/activate
pip install fastapi uvicorn
uvicorn server:app --host 0.0.0.0 --port 8000
```

## PC setup (Windows PowerShell)

Install Python and Ollama first.

```powershell
ollama pull qwen3:8b
cd pc
py -m venv venv
venv\Scripts\python -m pip install ollama requests
venv\Scripts\python agent.py
```

If `raspberrypi.local` does not resolve, set `PI` in `agent.py` to the Pi's IP address.

## Example

```
You: move the servo to 30 degrees
```

## Limitations

- The API has no authentication. Use it on a trusted home network only.
- The reported angle is the last commanded angle; the SG90 gives no position feedback.
- Software PWM on the Pi 5 can cause some jitter.

## Roadmap

- Speech-to-text input
- Hardware PWM
- Second servo (pan-tilt)