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
drivebase.heading_control.pid(33000, 150, 5300, 2, 10) # kp = 30000, ki = 100, kd = 5300, integral_deadzone = 2, integral_rate = 10, Don't change!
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
    motordriveleft.dc(-5)
    motordriveright.dc(-5)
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
def run1() -> None: #RUN 1 - Pick up Samples, Krill, and Quadropus
    global runindex
    drivebase.settings(900, 900, 200, 600) # straight_speed = 400, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600)
    runindex += 1
    initrun(0)
    drivebase.straight(100)
    turnto(20)
    drivebase.straight(200)
    turnto(6)
    drivebase.straight(220)
    motorattachmentright.run_target(1100,400)
    turnto(15)
    drivebase.straight(20)
    motorattachmentright.run_target(1100,180)
    drivebase.straight(190)
    motorattachmentright.run_target(1100,600)
    motorattachmentright.run_target(1100,200)
    drivebase.straight(-50)
    motorattachmentright.run_target(1100,500)
    drivebase.straight(-100)
    turnto(-13)
    drivebase.straight(120)
    turnto(-2)
    drivebase.straight(250)
    turnto(0)
    motorattachmentleft.run_target(1100,400)
    motorattachmentleft.run_target(1100,100)
    drivebase.straight(-400)
    turnto(45)
    drivebase.straight(-550)    
    motorattachmentright.run_target(1100,0)

def run2() -> None:
    global runindex 
    runindex += 1 #Auto increment to next run
    
    # Alignment with a Jig. The center of the 
    # Robot hits the coral nursery handle when launched right
    initrun(0)
    drivebase.settings(900, 500, 800, 600) #straight_speed = 200, straight_acceleration = 500, turn_rate = 700, turn_acceleration = 600
    # Tuck Arm up the rest position
    # Move towards Coral Nursery
    #drivebase.straight(20)
    drivebase.straight(370)
    # Turn towards Kraken
    turnto(-102)
    # Move to lift the side arms and the mast of the Kraken 
    drivebase.straight(-85)
    turnto(-92)
    drivebase.straight(-60)
    drivebase.settings(900, 500, 700, 600) #straight_speed = 900, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600
    # Pickup treasure chest & push in the mast
    drivebase.straight(-120)  #-105 #-95 #-85 #-75 #-80 #-83,82,75,73,71,69
    drivebase.settings(900, 500, 700, 600) #straight_speed = 900, straight_acceleration = 500, turn_rate = 700, turn_acceleration = 600
    # Withdraw out of Kraken
    drivebase.straight(144)
    # Turn North and drive to align with Coral Nursery
    turnto(0)
    drivebase.straight(135) #110
    # Turn toward Kraken 
    turnto(-90) #-90,-92
    
    # Drive back to allow the attachment to swing up
    drivebase.straight(-20)
    motorattachmentright.run_target(1100,-725) 
    drivebase.settings(900, 400, 200, 600) #straight_speed = 100, straight_acceleration = 500, turn_rate = 200, turn_acceleration = 600
    
    # Push in coral buds
    drivebase.settings(900, 200, 200, 600) #straight_speed = 100, straight_acceleration = 500, turn_rate = 200, turn_acceleration = 600
    drivebase.straight(165) 
    #drivebase.settings(600, 900, 600, 500) #straight_speed = 600, straight_acceleration = 500, turn_rate = 100, turn_acceleration = 600
    motorattachmentright.stop()
    motorattachmentright.reset_angle(0)
    turnto(-89)
    # Pick up scuba diver
    motorattachmentright.run_target(1100,-95) 
    drivebase.settings(900, 600, 200, 600) #straight_speed = 100, straight_acceleration = 500, turn_rate = 200, turn_acceleration = 600

    drivebase.straight(-85) #100
    turnto(18.5)
    wait(500)
    # Drop off scuba diver
    
    motorattachmentright.run_target(1100,-80)
    drivebase.straight(150) #160, 140, 120, 80, 85, 150
    motorattachmentright.run_target(1100,100) 
    turnto(28)
    
    drivebase.settings(900, 900, 900, 600) #straight_speed = 900, straight_acceleration = 500, turn_rate = 900, turn_acceleration = 600
    drivebase.straight(-130) #150, -125
    motorattachmentright.run_target(1100,500)
    drivebase.straight(-600) # come back to home base

def run3() -> None: #  Drop off boat & shark
    global runindex
    runindex += 1 #Auto increment to next run
    initrun(0)
    drivebase.settings(950, 500, 1100, 1100)#set speed 900
    drivebase.straight(150)
    drivebase.settings(950, 900, 1100, 1100)#set speed 900
    motorattachmentright.run_target(1100,-450) #latch on to boat
    drivebase.straight(920) #go forward with boat
    motorattachmentright.run_target(1100,-100,wait=False) #release boat
    motorattachmentleft.run_target(1100,-550)
    drivebase.settings(950, 750, 1100, 1100)#set speed 900
    drivebase.straight(-270)
    drivebase.settings(950, 900, 1100, 1100)#set speed 900
    motorattachmentleft.run_target(400,0)#
    drivebase.straight(-217)#-232
    turnto(-52)
    drivebase.settings(950, 950, 1100, 1100)#set speed 900
    drivebase.straight(425)
    drivebase.settings(950, 950, 1100, 1100)#set speed 900
    drivebase.straight(-150)
    turnto(3.5)
    drivebase.straight(1500)
    drivebase.settings(950, 1000, 1100, 1100)#set speed 900

    



def run4() -> None:#collection 
    global runindex
    drivebase.settings(900, 900, 200, 600) # straight_speed = 400, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600)
    runindex += 1 #Auto increment to next run
    initrun(0)
    drivebase.straight(250)#241
    turnto(-45)
    motorattachmentleft.run_target(1100,200)
    drivebase.straight(110) #collect creature
    drivebase.straight(-100)
    turnto(-5)
    motorattachmentleft.run_target(1100,-50)
    drivebase.straight(230)
    motorattachmentleft.run_target(1100,200)
    drivebase.straight(90)
    turnto(20)
    motorattachmentleft.run_target(1100,-20)
    drivebase.straight(50)
    motorattachmentleft.run_target(1100,200)#collect plankton sample
    drivebase.straight(-100)
    turnto(5)
    drivebase.straight(400)
    drivebase.straight(-150)
    motorattachmentright.run_target(1100,350)
    turnto(-35)
    drivebase.straight(-60)
    motorattachmentright.run_target(1100,0)
    drivebase.straight(100)
    turnto(-2)
    drivebase.straight(-650)
    motorattachmentleft.run_target(1100,350)
    """drivebase.straight(-190)# come back
    turnto(-2)#0
    drivebase.straight(250)
    turnto(-15)
    drivebase.straight(225)#200
    drivebase.straight(-100)
    turnto(45)
    drivebase.straight(160)
    drivebase.straight(-50) #-110
    turnto(85) #85,85
    drivebase.straight(120) #collect plankton sample
    drivebase.straight(-140)#160
    turnto(180)#190
    #drivebase.straight(300)
    #turnto(170)
    drivebase.straight(2300)#2000"""
    drivebase.settings(400, 500, 200, 600)
    
    
def run5() -> None:#krill
    global runindex 
    runindex += 1 #Auto increment to next run
    initrun(0)
    drivebase.settings(900, 900, 300, 600)
    drivebase.straight(670)
    turnto(43)
    drivebase.settings(200, 300, 300, 600) #straight_speed = 200, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600
    drivebase.straight(400) #Drop off krill
    drivebase.settings(900, 500, 300, 600) #straight_speed = 400, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600
    wait(400)
    drivebase.straight(-250)
    turnto(-45)
    drivebase.straight(-130)
    motorattachmentright.run_target(805, -350) #
    turnto(7)
    drivebase.straight(-900)#2

def run6() -> None:#Shark, Angler Fish, Quadropus
    global runindex
    runindex += 1
    initrun(0)
    drivebase.settings(900, 900, 200, 600)
    drivebase.straight(450)
    turnto(27)
    drivebase.straight(470)
    #turnto(35)
   # drivebase.straight(150)
    drivebase.straight(-220)
    turnto(55)
    drivebase.straight(335)
    turnto(20)
    drivebase.straight(100)
    drivebase.straight(-100)
    turnto(55)
    #motorattachmentleft.run_target(1100,-150)
    drivebase.straight(275)
    #motorattachmentright.run_target(500,-250)
    drivebase.settings(900, 900, 200, 600)
    #drivebase.straight(170)
    turnto(90)
    drivebase.straight(50)
    motorattachmentleft.run_target(1100,700)
    drivebase.straight(-50)
    turnto(50)
    drivebase.straight(-700)
    turnto(20)
    drivebase.straight(-600)
    drivebase.settings(400, 500, 200, 600)

def run7() -> None: #dumpster run
    global runindex
    runindex += 1
    initrun(0)
    drivebase.straight(180)
    motorattachmentleft.run_target(300,-300)
    drivebase.straight(-50)
    motorattachmentleft.run_target(1100, 0)
    drivebase.straight(-300)
    
    
def run8() -> None: #submersible
    global runindex
    runindex += 1
    drivebase.settings(900, 900, 900, 900)
    initrun(0)
    drivebase.straight(750)
    turnto(-90)
    drivebase.straight(180)
    motorattachmentright.run_angle(1110, -250)# Make attachment move so the 2 whales can be seen
    motorattachmentright.run_angle(1110, 100)#250, 250
    drivebase.straight(220)
    turnto(-45)
    motorattachmentright.run_angle(1100, 50, wait=False)
    drivebase.straight(160)
    drivebase.straight(-7)
    motorattachmentleft.run_target(1110, -350) #Send the submersible to the other team
    wait(1000)
    drivebase.straight(-200)
    turnto(45)
    drivebase.straight(-150)
    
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
    [digits[7], run7],
    [digits[8], run8],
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
