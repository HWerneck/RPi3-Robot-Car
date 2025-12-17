import gpiozero as gpio
from time import sleep
import numpy as np

#Motor activation function
def drive(speedR, speedL):
	if (speedR >= 0):
		motorR.forward(speedR)
	else:
		motorR.backward(-speedR)
	if (speedL >= 0):
		motorL.forward(speedL)
	else:
		motorL.backward(-speedL)

#Main function
#Motors setup
motorR = gpio.Motor(18, 23, 1)
motorL = gpio.Motor(17, 22, 1)

speedR = 1
speedL = 1
drive(speedR, speedL)
time.sleep(2)

speedR = -1
speedL = 0
drive(speedR, speedL)
time.sleep(2)