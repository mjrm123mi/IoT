#Test Fan
from machine import Pin
import time

#Initalisierung Fan
ventilator = Pin(16, Pin.OUT)

RELAY_PIN = 16 # The ESP32 pin GPIO16 connected to the fan via relay pin

# Initialize the relay pin as an output
relay = Pin(RELAY_PIN, Pin.OUT)


while True:
    relay.value(1)  # Turn on fan for 5 seconds
    time.sleep(5)
    relay.value(0)  # Turn off fan for 5 seconds
    time.sleep(5)
