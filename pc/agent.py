import ollama, requests

PI = "http://raspberrypi.local:8000/servo"
MODEL = "qwen3:8b"
client = ollama.Client(timeout=180)# fail instead of hanging forever

def set_servo_angle(angle: float) -> str:
    """Move the servo to an absolute angle.

    Args:
        angle: Target angle in degrees, from 0 to 180.
    """
    r = requests.post(PI, json={"angle": float(angle)}, timeout=5)
    r.raise_for_status()
    return f"Servo set to {angle} degrees"

TOOLS = {"set_servo_angle": set_servo_angle}
messages = []

def system_message():
    r = requests.get(PI, timeout=5)
    r.raise_for_status()
    return {"role": "system", "content":
        f"You control one servo. Its current commanded angle is {r.json()['angle']} degrees. "
        "Use the tool to move it. Never claim it moved unless the tool succeeded. "
        "Keep replies short."}

def ask(text):
    messages.append({"role": "user", "content": text})
    for _ in range(5):
        res = client.chat(model=MODEL, messages=[system_message()] + messages,
                          tools=list(TOOLS.values()), think=False)
        messages.append(res.message)
        if not res.message.tool_calls:
            return res.message.content
        for call in res.message.tool_calls:
            name, args = call.function.name, call.function.arguments
            print(f"  [tool] {name}({args})")
            try:
                result = TOOLS[name](**args)
            except Exception as e:
                result = f"Error: {e}"
            messages.append({"role": "tool", "tool_name": name, "content": result})
    return "Stopped: too many tool calls."

while True:
    text = input("\nYou: ").strip()
    if text.lower() in ("q", "quit"):
        break
    if text:
        try:
            print("Ollama:", ask(text))
        except Exception as e:
            print("Error:", e)