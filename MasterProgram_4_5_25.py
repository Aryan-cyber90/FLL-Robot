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
    motordriveleft.dc(-10)
    motordriveright.dc(-10)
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
     drivebase.settings(900, 900, 200, 600) # straight_speed = 400, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600)
     runindex += 1
     initrun(0)
     drivebase.drive(900,13)
     wait(1200)
     drivebase.straight(90)
     motorattachmentright.run_target(1100,500)
     motorattachmentright.run_target(1100,200)
     drivebase.straight(190)
     motorattachmentright.run_target(1100,400)
     motorattachmentright.run_target(1100,100)
     drivebase.straight(-30)
     motorattachmentright.run_target(1100,500)
     drivebase.straight(-100)
     turnto(-13)
     drivebase.straight(140)
     turnto(0)
     drivebase.straight(200)
     motorattachmentleft.run_target(1100,350)
     motorattachmentleft.run_target(1100,00)
     drivebase.straight(-50)
     drivebase.drive(-900,20)
     wait(5000)
 
def run2() -> None:
      global runindex
      runindex += 1
      initrun(0)
      drivebase.settings(200, 300, 200, 600)
      drivebase.straight(400)
      turnto(-0.5)
      drivebase.straight(250)
      motorattachmentright.run_target(1100,-1200,wait=False)
      motorattachmentleft.run_target(1100,-1200)
      motorattachmentright.run_target(1100, -800)
      wait(500)
      drivebase.settings(900,900,900,900)
      drivebase.straight(-500)
  
 
def run3() -> None:
      global runindex
      runindex += 1 #Auto increment to next run
      # Alignment with a Jig. The center of the 
      # Robot hits the coral nursery handle when launched right
      initrun(0)
      drivebase.settings(900, 500, 800, 600) #straight_speed = 200, straight_acceleration = 500, turn_rate = 700, turn_acceleration = 600
      # Tuck Arm up the rest position
      # Move towards Coral Nursery
      #drivebase.straight(20)
      drivebase.straight(520)
      # Turn towards Kraken
      turnto(90)
      # Move to lift the side arms and the mast of the Kraken 
      drivebase.settings(900, 400, 700, 600) #straight_speed = 900, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600
      # Pickup treasure chest & push in the mast
      drivebase.straight(320)  #-105 #-95 #-85 #-75 #-80 #-83,82,75,73,71,69
      drivebase.settings(900, 500, 700, 600) #straight_speed = 900, straight_acceleration = 500, turn_rate = 700, turn_acceleration = 600
      motorattachmentright.run_angle(700,500)
      drivebase.straight(-210)  #-105 #-95 #-85 #-75 #-80 #-83,82,75,73,71,69
      turnto(180)
      drivebase.straight(-450)
      motorattachmentleft.run_target(1100,-200)
      drivebase.drive(900,10)
      wait(2500)
  
 
def run4() -> None: #  Drop off boat & shark
      global runindex
      runindex += 1
      initrun(0)
      drivebase.settings(950, 500, 1100, 1100)#set speed 900
      drivebase.straight(245)
      drivebase.settings(950, 900, 1100, 1100)#set speed 900
      motorattachmentright.run_target(1100,-400) #latch on to boat
      drivebase.straight(920) #go forward with boat
      motorattachmentright.run_target(1100,0) #release boat
      motorattachmentleft.run_target(1100,-600)
      drivebase.settings(950, 1050, 1100, 1100)#set speed 900
      turnto(0)
 
      drivebase.straight(-280)
 
 
     #-330
      turnto(-92) #-48 
      
      drivebase.settings(950, 250, 1100, 1100)#set speed 900
      drivebase.straight(245)
      turnto(-64)
      
      drivebase.settings(950, 1050, 1100, 1100)#set speed 900
      drivebase.straight(-190)
      
      turnto(-15)
      drivebase.drive(900,17)
      wait(3500)
drivebase.heading_control.pid(50000, 2000, 5300, 2, 10) # kp = 30000, ki = 100, kd = 5300, integral_deadzone = 2, integral_rate = 10, Don't change!
 #drivebase.heading_control.pid(3000,200,100,5,10) 
def run5() -> None:#collection 
      
      global runindex
      drivebase.settings(900, 900, 200, 600) # straight_speed = 400, straight_acceleration = 500, turn_rate = 300, turn_acceleration = 600)
      runindex += 1 #Auto increment to next run
      initrun(0)
     
      drivebase.straight(240)#241,250
      turnto(-45)
      motorattachmentleft.run_target(1100,200)
      drivebase.straight(113) #collect creature,110
      drivebase.straight(-50)
      turnto(-5)
      motorattachmentleft.run_target(1100,-50)
      drivebase.drive(900,23)
      wait(900)
      drivebase.straight(20)
      turnto(22)
      drivebase.straight(-20)
      motorattachmentleft.run_target(1100,200)
      drivebase.straight(-20)
      turnto(3)
      drivebase.straight(250)
      motorattachmentright.run_target(1100,350)
      drivebase.straight(-170)#-180
      turnto(-45)
      drivebase.straight(-90)#-100
      motorattachmentright.run_target(1100,0)
      drivebase.straight(120)
      turnto(-5)
      drivebase.straight(-600)
      turnto(35)
  
      '''
      drivebase.straight(70)
      turnto(20)
      motorattachmentleft.run_target(1100,-20)
      turnto(23)
      drivebase.straight(60)
      motorattachmentleft.run_target(1100,200)#collect plankton sample
      drivebase.straight(-100)
      turnto(5)
      drivebase.straight(400)
      drivebase.straight(-150)
      motorattachmentright.run_target(1100,350)
      turnto(-35)
      drivebase.straight(-95)#-60
      motorattachmentright.run_target(1100,0)
      drivebase.straight(100)
      turnto(-2)
      drivebase.straight(-600)
      turnto(45)
      motorattachmentleft.run_target(1100,-200)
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
      drivebase.settings(400, 500, 200, 600)'''
      
      
def run6() -> None:#shark
      global runindex 
      runindex += 1 #Auto increment to next run
      initrun(0)
      drivebase.settings(900, 900, 200, 600)
      drivebase.straight(300)
      motorattachmentright.run_target(1100,450)
      drivebase.straight(240)
      motorattachmentright.run_target(1100,-100)
      turnto(35)
      drivebase.straight(380)
      drivebase.straight(-260)
      turnto(60)
      drivebase.straight(650)
      turnto(92)
      drivebase.straight(120)
      motorattachmentleft.run_target(1110,400)
      turnto(80)
  
      drivebase.drive(-900,-30)
      wait(7000)
  
  
def run7() -> None:#krill
      global runindex
      runindex += 1
      initrun(0)
      drivebase.settings(700, 900, 200, 300) # straight_speed = 800, straight_acceleration = 900, turn_rate = 200, turn_acceleration = 600)
      drivebase.straight(665)#670,672
     
      turnto(43)#45,47
      
      #drivebase.settings(500, 900, 200, 600)# straight_speed = 500, straight_acceleration = 900, turn_rate = 200, turn_acceleration = 600)
      drivebase.straight(265)#230
      wait(1050)#500
      drivebase.settings(500, 900, 200, 600)# straight_speed = 500, straight_acceleration = 900, turn_rate = 200, turn_acceleration = 600)
      drivebase.straight(-130)
      turnto(90)
      drivebase.straight(-68)#-70, 72
      turnto(180)
      drivebase.settings(300, 600, 200, 600)# straight_speed = 500, straight_acceleration = 900, turn_rate = 200, turn_acceleration = 600)
      drivebase.straight(-250)#-270
      #drivebase.straight(20)
      motorattachmentright.run_target(1100,-250)#-260
      motorattachmentright.run_target(1100,-180)#
      drivebase.settings(900, 900, 200, 600)
      drivebase.drive(900,-20)
      wait(5000)
      #motorattachmentright.run_target(1100,0, wait= False)
      #drivebase.straight(400)
  
      
def run8() -> None: #submersible
      global runindex
      runindex += 1
      initrun(0)
      drivebase.settings(900,900,900,900)
      drivebase.straight(300)
      motorattachmentleft.run_target(400,-300)
      drivebase.straight(-200)
      #motorattachmentleft.run_target(400,-500)
      #motorattachmentleft.run_target(900,-
      #drivebase.straight(-200)
      stopmotors()
      motorattachmentleft.run_target(1100,0)
      wait(2000)
      initrun(0)
      motorattachmentright.run_target(1100,-1100)
      drivebase.drive(900,-24)
      wait(2000)
      drivebase.straight(90)
      turnto(-60)
      drivebase.straight(170)
      motorattachmentright.run_target(1100,-800)
      wait(1000)
      drivebase.straight(-150)
      wait(500)
      turnto(-114)
      drivebase.straight(500)
      drivebase.straight(-30)
      turnto(-90)
      drivebase.straight(-180)
 
def run9() -> None: #submersible
     global runindex
 
     drivebase.straight(500)
     drivebase.straight(-500)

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