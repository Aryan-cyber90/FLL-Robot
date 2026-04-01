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

#RUN 1 - Pick up Samples, Krill, and Quadropus
def run1() -> None: 
    global runindex
    drivebase.settings(900, 900, 200, 600) # straight_speed = 900, straight_acceleration = 900, turn_rate = 200, turn_acceleration = 600)
    runindex += 1
    initrun(0)
    # Drive forward with the Capture frame raised
    drivebase.straight(100)
    turnto(20)
    drivebase.straight(200)
    turnto(6)
    drivebase.straight(220)

    # First release of the capture frame to trap samples, etc.
    motorattachmentright.run_target(1100,400)
    turnto(15)
    drivebase.straight(20)
    motorattachmentright.run_target(1100,180)
    drivebase.straight(190)
    # Hit the flower bed
    motorattachmentright.run_target(1100,600)
    motorattachmentright.run_target(1100,200)
    drivebase.straight(-50)
    motorattachmentright.run_target(1100,500)
    drivebase.straight(-100)
    turnto(-13)
    drivebase.straight(120)
    turnto(-2)
    drivebase.straight(250)

    # Align with the north wall
    turnto(0)

    # Release the left attachment to launch the shark
    motorattachmentleft.run_target(1100,400)
    motorattachmentleft.run_target(1100,100)
    
    # Drive back home
    drivebase.straight(-400)
    turnto(45)
    drivebase.straight(-550)    
    motorattachmentright.run_target(1100,0)

#Run 2 Pick up and drop scuba diver, push in coarl buds, push in shark, raise up the mast, get treasure chests
def run2() -> None:
    global runindex 
    runindex += 1 #Auto increment to next run
    
    # Alignment with a Jig. The center of the 
    # Robot hits the coral nursery handle when launched right
    initrun(0)
    drivebase.settings(900, 500, 300, 600) #straight_speed = 200, straight_acceleration = 500, turn_rate = 700, turn_acceleration = 600
    # Tuck Arm up the rest position
    # Move towards Coral Nursery
    drivebase.straight(370)
    # Turn towards Kraken
    turnto(-94)
    # Move to lift the side arms and the mast of the Kraken 
    drivebase.straight(-150)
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
    turnto(-92) #-90,-92
    
    # Drive back to allow the attachment to swing up
    drivebase.straight(-20)
    motorattachmentright.run_target(1100,-660) 
    drivebase.settings(500, 900, 200, 600) #straight_speed = 100, straight_acceleration = 500, turn_rate = 200, turn_acceleration = 600
    
    # Push in coral buds
    drivebase.straight(120) 
    drivebase.settings(600, 900, 900, 600) #straight_speed = 600, straight_acceleration = 500, turn_rate = 100, turn_acceleration = 600
    motorattachmentright.stop()
    motorattachmentright.reset_angle(0)
    
    # Pick up scuba diver
    motorattachmentright.run_target(1100,-120) 
    drivebase.straight(-85) #100
    turnto(15) #13
    
    # Drop off scuba diver
    drivebase.straight(150) #160, 140, 120, 80, 85, 150
    motorattachmentright.run_target(1100,50) 
    wait(500)
    drivebase.settings(900, 900, 900, 600) #straight_speed = 900, straight_acceleration = 500, turn_rate = 900, turn_acceleration = 600
    drivebase.straight(-130) #150, -125
    motorattachmentright.run_target(1100,500)
    drivebase.straight(-600) # come back to home base

#  Drop off boat & carry items to right base
def run3() -> None: 
    global runindex
    runindex += 1 #Auto increment to next run
    initrun(0)
    drivebase.settings(900, 800, 900, 900)#set speed 900
    motorattachmentright.run_target(500,-450) #latch on to boat
    drivebase.straight(940) #go forward with boat
    motorattachmentright.run_target(500,-100) #release boat
    
    # Turn back
    drivebase.straight(-420)
    drivebase.settings(900, 950, 1100, 1100)
    
    # Turn towards and Ram into Harpoon
    turnto(-50)
    drivebase.straight(500)
    drivebase.straight(-100)
    
    # Turn and drive towards Right base
    turnto(13)
    drivebase.straight(1100)

# Creature + sample + Krill collection 
def run4() -> None:
    global runindex
    drivebase.settings(900, 900, 200, 600) # straight_speed = 400, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600)
    runindex += 1 #Auto increment to next run
    initrun(0)
    drivebase.straight(200)
    turnto(-45)

    # Collect creature
    drivebase.straight(320) 
    drivebase.straight(-190)
    turnto(0)
    drivebase.straight(250)
    turnto(-15)
    drivebase.straight(200)
    drivebase.straight(-100)
    turnto(45)
    drivebase.straight(160)
    drivebase.straight(-50) #-110
    turnto(85) #85,85
    drivebase.straight(120) #collect plankton sample
    drivebase.straight(-160)
    turnto(190)
    drivebase.straight(300)
    
    # Drive back home
    turnto(170)
    drivebase.straight(2000)
    drivebase.settings(400, 500, 200, 600)
    
# Feed Orca some krill
def run5() -> None:
    global runindex 
    runindex += 1 #Auto increment to next run
    initrun(0)
    drivebase.settings(900, 900, 300, 600)
    drivebase.straight(670)
    turnto(45)
    drivebase.settings(200, 500, 300, 600) #straight_speed = 200, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600
    drivebase.straight(400) #Drop off krill
    drivebase.settings(400, 500, 300, 600) #straight_speed = 400, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600
    wait(400)
    drivebase.straight(-250)
    turnto(-45)
    drivebase.straight(-150)

    # Flip the bird
    motorattachmentright.run_target(805, -350) #
    turnto(7)
    drivebase.straight(-900)#2

# Shark, Angler Fish, Quadropus
def run6() -> None:
    global runindex
    runindex += 1
    initrun(0)
    drivebase.settings(900, 900, 200, 600)
    drivebase.straight(450)
    turnto(27)
    
    # Drop the shark
    drivebase.straight(470)
    #turnto(35)
   # drivebase.straight(150)
    drivebase.straight(-220)
    turnto(55)
    drivebase.straight(320)
    turnto(20)

    # Push the lever
    drivebase.straight(100)
    drivebase.straight(-100)
    turnto(55)
    motorattachmentleft.run_target(1100,-150)
    drivebase.straight(275)
    #motorattachmentright.run_target(500,-250)
    drivebase.settings(900, 900, 200, 600)
    #drivebase.straight(170)
    turnto(90)
    drivebase.straight(50)
    motorattachmentleft.run_target(400,100)
    drivebase.straight(-50)
    turnto(50)
    drivebase.straight(-700)
    turnto(20)
    drivebase.straight(-600)
    drivebase.settings(400, 500, 200, 600)

# Dumpster run
def run7() -> None: 
    global runindex
    runindex += 1
    initrun(0)
    drivebase.straight(180)
    motorattachmentleft.run_target(300,-300)
    drivebase.straight(-50)
    motorattachmentleft.run_target(1100, 0)
    drivebase.straight(-300)
    
# Submersible
def run8() -> None: 
    global runindex
    runindex += 1
    initrun(0)
    drivebase.straight(750)
    turnto(-90)
    drivebase.straight(180)
    motorattachmentright.run_angle(1110, -250)

    # Make attachment move so the 2 whales can be seen
    motorattachmentright.run_angle(1110, 100)#250, 250
    drivebase.straight(220)
    turnto(-45)
    drivebase.straight(155)

    #Send the submersible to the other team
    motorattachmentleft.run_target(1110, -450) 
    drivebase.straight(-200)
    turnto(45)
    drivebase.straight(-150)
    
# ================================ Image bitmaps ================================
digits = [
    # 0
    Matrix([[0,1,1,1,0],
            [0,1,0,1,0],
            [0,1,0,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0]]) * 100,
    # 1
    Matrix([[0,0,1,0,0],
            [0,1,1,0,0],
            [0,0,1,0,0],
            [0,0,1,0,0],
            [0,1,1,1,0]]) * 100,
    #2
    Matrix([[0,1,1,1,0],
            [0,0,0,1,0],
            [0,1,1,1,0],
            [0,1,0,0,0],
            [0,1,1,1,0]]) * 100,
    #3
    Matrix([[0,1,1,1,0],
            [0,0,0,1,0],
            [0,1,1,1,0],
            [0,0,0,1,0],
            [0,1,1,1,0]]) * 100,
    #4
    Matrix([[0,1,0,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0],
            [0,0,0,1,0],
            [0,0,0,1,0]]) * 100,
    #5
    Matrix([[0,1,1,1,0],
            [0,1,0,0,0],
            [0,1,1,1,0],
            [0,0,0,1,0],
            [0,1,1,1,0]]) * 100,
    #6
    Matrix([[0,1,1,1,0],
            [0,1,0,0,0],
            [0,1,1,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0]]) * 100,
    #7
    Matrix([[0,1,1,1,0],
            [0,0,0,1,0],
            [0,0,1,0,0],
            [0,1,0,0,0],
            [0,1,0,0,0]]) * 100,
    #8
    Matrix([[0,1,1,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0],
            [0,1,0,1,0],
            [0,1,1,1,0]]) * 100,
    #9
    Matrix([[0,1,0,1,0],
            [0,1,0,1,0],
            [0,0,1,0,0],
            [0,1,0,1,0],
            [0,0,1,0,0]]) * 100,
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
    [digits[9], run9],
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