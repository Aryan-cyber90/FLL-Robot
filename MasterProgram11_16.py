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
    drivebase.settings(500, 500, 200, 600) # straight_speed = 400, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600)
    runindex += 1
    initrun(0)
    drivebase.straight(100)
    turnto(20)
    drivebase.straight(200)
    turnto(5)
    drivebase.straight(220)
    motorattachmentright.run_target(1100,850)
    turnto(15)
    drivebase.straight(50)
    motorattachmentright.run_target(1100,580)
    drivebase.straight(180)
    motorattachmentright.run_target(1100,850)
    motorattachmentright.run_target(1100,650)
    drivebase.straight(-100)
    motorattachmentright.run_target(1100,850)
    drivebase.straight(-100)
    turnto(-10)
    drivebase.straight(120)
    turnto(-6)
    drivebase.straight(250)
    motorattachmentleft.run_target(1100,500)
    motorattachmentleft.run_target(1100,0)
    drivebase.straight(-600)
    turnto(50)
    drivebase.straight(-2000)
    motorattachmentright.run_target(1100,0)







    '''
    drivebase.straight(140)
    #motorattachmentleft.run_target(1100,400)
    #motorattachmentleft.run_target(1100,100)
    #motorattachmentright.run_target(1100,-1000) #
    drivebase.straight(-300)

    turnto(30)
    drivebase.straight(400)
    wait(500)
    drivebase.straight(150)
    drivebase.straight(-150)
    turnto(-20)
    drivebase.straight(160)
    turnto(0)
    drivebase.straight(250)
    motorattachmentright.run_target(110000,-700)
    motorattachmentleft.run_target(11000,700)
    wait(500)
    motorattachmentleft.run_target(1100,100)
    drivebase.straight(-1000)
'''


def run2() -> None:
    global runindex #Run 2 Pick up and drop scuba diver, push in coarl buds, push in shark, raise up the mast, get tresu re chests
    runindex += 1 #Auto increment to next run
    initrun(0)
    drivebase.settings(200, 500, 700, 600) #straight_speed = 200, straight_acceleration = 500, turn_rate = 700, turn_acceleration = 600
    motorattachmentright.run_target(700,100)
    drivebase.straight(400)
    turnto(-90)
    drivebase.straight(-200)
    drivebase.settings(50, 500, 700, 600) #straight_speed = 400, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600
    drivebase.straight(-39) #pickup treause chest & push in the mast
    drivebase.settings(600, 500, 700, 600) #straight_speed = 600, straight_acceleration = 500, turn_rate = 700, turn_acceleration = 600
    drivebase.straight(170)
    turnto(0)
    drivebase.straight(110)
    turnto(-94) #-90,-92
    drivebase.straight(-20)
    motorattachmentright.run_target(500,-640) 
    drivebase.settings(100, 500, 200, 600) #straight_speed = 100, straight_acceleration = 500, turn_rate = 200, turn_acceleration = 600
    drivebase.straight(120) #push in coarl buds
    drivebase.settings(600, 500, 100, 600) #straight_speed = 600, straight_acceleration = 500, turn_rate = 100, turn_acceleration = 600
    motorattachmentright.stop()
    motorattachmentright.reset_angle(0)
    wait(500)
    motorattachmentright.run_target(500,-150) #Pick up scuba diver
    drivebase.straight(-85) #100
    turnto(14) #13
    drivebase.straight(170) #160, 140, 120, 80, 85, 150
    motorattachmentright.run_target(300,5) # drop off scuba diver
    drivebase.settings(900, 500, 900, 600) #straight_speed = 900, straight_acceleration = 500, turn_rate = 900, turn_acceleration = 600
    drivebase.straight(-135) #150, -125
    turnto(-45)
    drivebase.straight(300) #Push in shark
    drivebase.straight(-300)
    turnto(25)
    motorattachmentright.run_target(500,600)
    drivebase.straight(-500) # come back to home base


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

def run3() -> None: # pick up boat and drop off reef segments
    global runindex
    runindex += 1 #Auto increment to next run
    drivebase.settings(100, 500, 100, 600) #straight_speed = 100, straight_acceleration = 500, turn_rate = 100, turn_acceleration = 600
    drivebase.straight(75) # Drop of reaf seggments
    drivebase.settings(400, 500, 100, 600) #straight_speed = 400, straight_acceleration = 500, turn_rate = 100, turn_acceleration = 600
    drivebase.straight(-300)
    wait(3000)
    initrun(0)
    drivebase.straight(400) #430, 250, 430
    drivebase.settings(400, 500, 100, 600) #straight_speed = 400, straight_acceleration = 500, turn_rate = 100, turn_acceleration = 600
    motorattachmentright.run_angle(1000,-280) #Drop claw into boat 
    drivebase.straight(300) # Take boat from starting positon
    drivebase.settings(600, 500, 100, 600) #straight_speed = 600, straight_acceleration = 500, turn_rate = 100, turn_acceleration = 600
    turnto(-170)
    drivebase.straight(400)
    turnto(-230)   
    drivebase.straight(200) #Bring boat home
    motorattachmentright.run_angle(1000,300) #Lift up for next run
    motorattachmentleft.run_angle(1000,660)#Push down for next run
    drivebase.stop() # stop the drivebase motors

def run4() -> None: #  Drop off boat & shark
    global runindex
    runindex += 1 #Auto increment to next run
    initrun(0)
    motorattachmentright.run_target(500,-500)
    drivebase.straight(900)
    motorattachmentright.run_target(500,-300)
    turnto(-25)
    motorattachmentright.run_target(500,-500)
    drivebase.straight(-450)
    motorattachmentright.run_target(500,0)

















    '''drivebase.settings(900, 900, 200, 600) #straight_speed = 900, straight_acceleration = 900, turn_rate = 200, turn_acceleration = 600
    drivebase.straight(705)
    turnto(-35) #27,#30,32
    drivebase.straight(300) #350,320
    motorattachmentleft.run_target(1000,-200)  #Lift up attachment to drop off shark
    drivebase.straight(-350)
    turnto(26) #26
    motorattachmentleft.run_target(1000,-600)
    drivebase.straight(310) #290
    drivebase.reset
    drivebase.stop
    turnto(-5) 
    drivebase.straight(240) #Push in boat
    drivebase.stop()
    drivebase.straight(-345)#340
    turnto(-90)
    drivebase.straight(175) #150,160,180,175
    turnto(0) #-10,5
    drivebase.straight(1200) #Come to right base
'''

def run5() -> None: 
    global runindex
    drivebase.settings(900, 500, 200, 600) # straight_speed = 400, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600)
    runindex += 1 #Auto increment to next run
    initrun(0)
    drivebase.straight(200)
    turnto(-45)
    drivebase.straight(300) #collect creature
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
    turnto(170)
    drivebase.straight(2000)

    drivebase.settings(400, 500, 200, 600)
    

    


def run6() -> None:
    global runindex 
    runindex += 1 #Auto increment to next run
    initrun(0)
    drivebase.settings(900, 700, 200, 600)
    drivebase.straight(270)
    turnto(30)
    drivebase.straight(650)
    #turnto(35)
   # drivebase.straight(150)
    drivebase.straight(-220)
    turnto(55)
    drivebase.straight(400)
    motorattachmentright.run_target(500,-250)

    drivebase.settings(900, 900, 200, 600)
    drivebase.straight(160)
    turnto(90)
    drivebase.straight(50)
    motorattachmentleft.run_target(400,100)
    drivebase.straight(-50)
    turnto(50)
    drivebase.straight(-700)
    turnto(20)
    drivebase.straight(-600)
    drivebase.settings(400, 500, 200, 600)




def run7() -> None:#krill
    global runindex
    runindex += 1
    initrun(0)
    drivebase.straight(670)
    turnto(45)
    drivebase.settings(200, 500, 300, 600) #straight_speed = 200, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600
    drivebase.straight(400) #Drop off krill
    drivebase.settings(400, 500, 300, 600) #straight_speed = 400, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600
    wait(400)
    drivebase.straight(-250)
    turnto(-45)
    drivebase.straight(-135)
    motorattachmentright.run_target(805, -350) #
    turnto(7)
    drivebase.straight(-900)




def run8() -> None: #submersible
    global runindex
    runindex += 1
    initrun(0)
    drivebase.straight(770)
    turnto(-90)
    drivebase.straight(190)
    motorattachmentright.run_angle(150, -200)# Make attachment move so the 2 whales can be seen
    motorattachmentright.run_angle(200, 50)
    drivebase.straight(220)
    turnto(-45)
    drivebase.straight(115)
    motorattachmentleft.run_target(1100, -3500) #Send the submersible to the other team
    drivebase.straight(-200)



def run9() -> None: #dumpster run
    global runindex
    motorattachmentright.run_target(500,-180)
        
    '''runindex += 1
    initrun(0)
    drivebase.straight(200)
    motorattachmentleft.run_target(300,-200)
    drivebase.straight(-300)'''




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

