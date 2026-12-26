from fastapi import FastAPI
from pydantic import BaseModel, Field
from gpiozero import AngularServo

app = FastAPI()
servo = AngularServo(18,initial_angle=90,min_angle=0,max_angle=180,min_pulse_width=0.001,
                     max_pulse_width=0.002)

class Move(BaseModel):
    angle:float = Field(ge=0,le=180)

@app.post("/servo")
def move(cmd:Move):
    servo.angle = cmd.angle
    return {"angle": cmd.angle}

@app.get("/servo")
def status():
    return {"angle": round(servo.angle, 1)}