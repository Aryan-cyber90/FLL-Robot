from pybricks.hubs import InventorHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop, Icon
from pybricks.robotics import DriveBase
from pybricks.tools import wait, Matrix

hub = InventorHub()
hub.system.set_stop_button((Button.BLUETOOTH))

# Robot configuration
motorattachmentleft = Motor(Port.B)
motorattachmentright = Motor(Port.F)

motordriveleft = Motor(Port.A, Direction.COUNTERCLOCKWISE)
motordriveright = Motor(Port.E)
print(motorattachmentleft.control.limits())
motorattachmentleft.control.limits(1110, 10000, 190)
print(motorattachmentright.control.limits())
motorattachmentright.control.limits(1110, 10000, 190)
drivebase = DriveBase(motordriveleft, motordriveright, wheel_diameter = 56, axle_track = 80)
drivebase.use_gyro(True)
print(drivebase.settings())
drivebase.settings(400, 500, 200, 600) # straight_speed = 400, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600)
print(drivebase.heading_control.pid())
drivebase.heading_control.pid(30000, 100, 5300, 2, 10) # kp = 30000, ki = 100, kd = 5300, integral_deadzone = 2, integral_rate = 10, Don't change!
#drivebase.heading_control.pid(3000,200,100,5,10)


Attachment1 = motorattachmentleft
Attachment2 = motorattachmentright

# Wait for IMU to calibrate
hub.light.on(Color.RED)
while not hub.imu.ready(): pass
hub.light.on(Color.MAGENTA)

# ================================ Helper functions ================================

def stopmotors() -> None:
    """Stops all motors to coast.

    """

    motorattachmentleft.stop()
    motorattachmentright.stop()
    drivebase.stop()

def turnto(angle: Number) -> None:
    """Turns to the specified absolute angle.

    Arguments:
        angle (Number, deg): The target angle

    """

    drivebase.turn(angle - hub.imu.heading())
    
def initrun(angle: Number) -> None:
    """Starts the run by ramming backward into the wall.

    Arguments:
        angle (Number, deg): The angle the robot is initially facing

    """

    hub.system.set_stop_button((Button.CENTER))

    # Drive backwards a bit, unregulated
    motordriveleft.dc(-40)
    motordriveright.dc(-40)
    wait(500)
    drivebase.brake()

    # Reset angles
    hub.imu.reset_heading(angle)
    motordriveleft.reset_angle(0)
    motordriveright.reset_angle(0)
    drivebase.reset()
    motorattachmentleft.reset_angle(0)
    motorattachmentright.reset_angle(0)

def catcherr(err: BaseException) -> bool:
    stopmotors()

    print(repr(err))

    if isinstance(err, SystemExit) and not any(hub.buttons.pressed()):
        # If a SystemExit is triggered but no button was pressed on the hub,
        # it means you clicked the abort button in the IDE

        hub.speaker.beep(50, 50)
        return True

    hub.light.on(Color.RED)
    hub.speaker.beep(100, 50)
    return False

# ================================ Run code ================================

def run1() -> None:
    global runindex
#RUN 1 - Pick up Samples, Krill, and Quadropus
    initrun(0)
    drivebase.straight(250)
    turnto(-40)
    drivebase.straight(250)
    drivebase.straight(-200)
    turnto(0)
    drivebase.straight(250)
    turnto(-15)
    drivebase.straight(200)
    drivebase.straight(-100)
    turnto(40)
    #drivebase.settings(800, 500, 200, 600)
    drivebase.straight(120)
    #drivebase.settings(400, 500, 200, 600)
    drivebase.straight(-120)
    turnto(70)
    drivebase.straight(120)
    drivebase.straight(-130)
    turnto(-75)
    drivebase.straight(450)
    motorattachmentleft.run_target(100, -150)
    motorattachmentleft.run_target(1110, -800, wait = False)
    turnto(-108)
    drivebase.straight(250)
    drivebase.straight(-200)
    turnto(-75)
    drivebase.straight(100)
    motorattachmentright.run_target(300, -200)
    drivebase.straight(100)
    motorattachmentright.run_target(100, 10)
   #drivebase.straight(130)
   #motorattachmentright.run_target(900, -100)
    turnto(-100)
    drivebase.straight(310)
    drivebase.settings(400, 500, 40, 600) 
    turnto(-110)
    drivebase.straight(310)
    turnto(-120)
    motorattachmentleft.run_target(900, 100)
   #turnto(210)
    #drivebase.straight(50)
    turnto(-140)
    #drivebase.straight(200)
   # turnto(200)
    drivebase.settings(400, 500, 200, 600) 
    drivebase.straight(1000)

    runindex += 1

    


def run2() -> None:
    global runindex #Run 2 Pick scuba, push rest of missions in.
    initrun(0)
    drivebase.settings(600, 500, 700, 600)
    motorattachmentright.run_target(700,100)
    drivebase.straight(400)
    turnto(-90)
    drivebase.straight(-200)
    drivebase.settings(50, 500, 700, 600) # straight_speed = 400, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600)
    drivebase.straight(-39)
    drivebase.settings(600, 500, 700, 600)
    drivebase.straight(170)
    turnto(0)
    drivebase.straight(110)
    turnto(-94) #-90,-92
    drivebase.straight(-20)
    motorattachmentright.run_target(500,-640) #(500,-620), (500,-640)
    drivebase.settings(100, 500, 200, 600)
    drivebase.straight(120)  #100
    drivebase.settings(600, 500, 100, 600)
    motorattachmentright.stop()
    motorattachmentright.reset_angle(0)
    wait(500)
    motorattachmentright.run_target(500,-150) #(500, -125), (500,-150), (500,-160)
    drivebase.straight(-85) #100
    #motorattachmentright.run_target(300,0.2) #(500,50) (500,10)
    turnto(13) #13
    #wait(2000)
    #motorattachmentright.run_target(100,5)
    #motorattachmentright.run_target(300,0.2) #(500,50) (500,10)
    drivebase.straight(170) #160, 140, 120, 80, 85
    motorattachmentright.run_target(300,5) #(500,50) (500,10)
    #motorattachmentright.run_target(500,75) 
    drivebase.settings(900, 500, 900, 600)
    drivebase.straight(-135) #150, -125
    turnto(-45)
    drivebase.straight(300)
    drivebase.straight(-300)
    turnto(25)
    motorattachmentright.run_target(500,600)
    drivebase.straight(-500) #-1000,-800

    runindex += 1
'''
def run3() -> None: # pick up and drop off coarl tree
    global runindex
    drivebase.settings(900, 900, 100, 600)
    drivebase.straight(420)
    drivebase.straight(-420)
    wait(2000)
    drivebase.straight(600)
    drivebase.stop()
    wait(1000)
    turnto(5)
    drivebase.settings(400, 500, 200, 600)
    drivebase.straight(-1000)

    initrun(0)
    

    runindex += 1
'''

def run3() -> None: # pick up boat and drop standing things/fern
    global runindex
    initrun(0)
    drivebase.settings(400, 500, 100, 600)
    drivebase.straight(200)
    drivebase.straight(-300)
    wait(3000)
    drivebase.straight(430) #430, 250
    drivebase.settings(400, 500, 100, 600)
    motorattachmentright.run_angle(1000,-280)
    drivebase.straight(300)
    drivebase.settings(600, 500, 100, 600)
    turnto(-170)
    drivebase.straight(400)
    turnto(-230)   
    drivebase.straight(250)
    motorattachmentright.run_angle(1000,280)
    motorattachmentleft.run_angle(1000,660)
    drivebase.stop()

    runindex += 1
    #wait(6000)

def run4() -> None: #  Dropping off boat & shark
    global runindex
    initrun(0)
    drivebase.settings(900, 900, 200, 600)
    drivebase.straight(705)
    turnto(-30) #27
    drivebase.straight(320) #350
    motorattachmentleft.run_target(1000,-300)
    drivebase.straight(-350)
    turnto(26)
    motorattachmentleft.run_target(1000,-600)
    drivebase.straight(290)
    turnto(0)
    #drivebase.turn(-10)
    #turnto(-10) #0
    drivebase.straight(250) #200,225,235,245,255,270,540,520,480,300,375,400,200,100,175,195,220,230,240
    motordriveleft.stop()
    motordriveright.stop()
    #drivebase.turn(-25) #15
    drivebase.straight(-340)
    turnto(-90)
    drivebase.straight(200) #150,160,180
    turnto(-2) #-10
    drivebase.straight(1200)
    runindex += 1

def run5() -> None: #  Dropping off boat & shark
    global runindex
    initrun(0)
  #  motorattachmentright.run_target(300, 100)
    drivebase.straight(670)
    turnto(45)
    drivebase.settings(200, 500, 300, 600)
    drivebase.straight(400)
    drivebase.settings(400, 500, 300, 600)
    wait(400)
    drivebase.straight(-250)
    turnto(-45)
    drivebase.straight(-135)
    motorattachmentright.run_target(805, -350)
    turnto(7)
    drivebase.straight(-900)

    runindex += 1
    


def run6() -> None:
    global runindex
    initrun(0)
  # motorattachmentleft.run_target(1000, 1000)
    drivebase.straight(770)
    turnto(-90)
    drivebase.straight(190)
    motorattachmentright.run_angle(150, -200)
    motorattachmentright.run_angle(200, 50)
    drivebase.straight(220)
    turnto(-45)
    drivebase.straight(115)
    motorattachmentleft.run_target(1100, -3500)
    drivebase.straight(-200)
    

    runindex += 1

# ================================ Image bitmaps ================================

digits = [
    Matrix([[0,1,1,1,0],
            [0,1,0,1,0],
            [0,1,0,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0]]) * 100,

    Matrix([[0,0,1,0,0],
            [0,1,1,0,0],
            [0,0,1,0,0],
            [0,0,1,0,0],
            [0,1,1,1,0]]) * 100,

    Matrix([[0,1,1,1,0],
            [0,0,0,1,0],
            [0,1,1,1,0],
            [0,1,0,0,0],
            [0,1,1,1,0]]) * 100,

    Matrix([[0,1,1,1,0],
            [0,0,0,1,0],
            [0,1,1,1,0],
            [0,0,0,1,0],
            [0,1,1,1,0]]) * 100,

    Matrix([[0,1,0,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0],
            [0,0,0,1,0],
            [0,0,0,1,0]]) * 100,

    Matrix([[0,1,1,1,0],
            [0,1,0,0,0],
            [0,1,1,1,0],
            [0,0,0,1,0],
            [0,1,1,1,0]]) * 100,

    Matrix([[0,1,1,1,0],
            [0,1,0,0,0],
            [0,1,1,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0]]) * 100,

    Matrix([[0,1,1,1,0],
            [0,0,0,1,0],
            [0,0,1,0,0],
            [0,1,0,0,0],
            [0,1,0,0,0]]) * 100,

    Matrix([[0,1,1,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0]]) * 100,

    Matrix([[0,1,1,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0],
            [0,0,0,1,0],
            [0,1,1,1,0]]) * 100,

]

# ================================ Master program ================================

# You can add more runs by adding another entry in the list below
runindex: int = 0
runs = [ # [Icon, Callback]
    [digits[1], run1],
    [digits[2], run2],
    [digits[3], run3],
    [digits[4], run4],
    [digits[5], run5],
    [digits[6], run6],
]
numruns: int = len(runs)

# Program is ready
hub.speaker.beep(900, 100)

while True:
    stopmotors()

    # Show selection
    hub.light.on(Color.GREEN)
    hub.display.icon(runs[runindex][0])

    # Wait for button press
    buttons = []
    while not any(buttons): buttons = hub.buttons.pressed()

    if Button.CENTER in buttons:
        # "Run selected" pressed

        hub.speaker.beep(1100, 50)

        # Wait for button released
        while any(hub.buttons.pressed()): pass
        hub.light.on(Color.WHITE)
        hub.display.off()

        try:
            # Do selected run
            runs[runindex][1]()
            stopmotors()
            hub.speaker.beep(800, 50)

        except BaseException as err:
            # An error happened
            if catcherr(err): raise # It was the abort button in the IDE, so end the program

        runindex %= numruns
        hub.system.set_stop_button((Button.BLUETOOTH))
        while Button.CENTER in hub.buttons.pressed(): pass

    elif Button.RIGHT in buttons:
        # "Next" pressed
        runindex = (runindex + 1) % numruns
        wait(200)
        hub.speaker.beep(600, 50)

    elif Button.LEFT in buttons:
        # "Previous" pressed
        runindex = (runindex + numruns - 1) % numruns
        wait(200)
        hub.speaker.beep(550, 50)
