#!/usr/bin/env pybricks-micropython

from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor, UltrasonicSensor
from pybricks.parameters import Port, Stop
from pybricks.tools import wait


ev3 = EV3Brick()
front_drive = Motor(Port.B)
back_drive = Motor(Port.C)
arms = Motor(Port.A)
sensor = UltrasonicSensor(Port.S4) 

while True:
    
    front_drive.run(-1080)
    back_drive.run(1080)
    
    if sensor.distance() < 200: 
        front_drive.stop()
        back_drive.stop()
        ev3.speaker.beep(880, 300)
        front_drive.run(1080)
        back_drive.run(-1080)

    else:
        front_drive.run(-1080)
        back_drive.run(1080)



