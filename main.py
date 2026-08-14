import dht
from machine import Pin
import ujson

#Idee: Medizinschrank Kühlung geht ab 25 Grad an um eigene Medikamente zu kühlen. Bei weniger als 20 Grad geht der Ventilator wieder aus.

sensor = dht.DHT22(Pin(4))

ventilator = Pin(16, Pin.OUT)

RELAY_PIN = 16 
THRESHOLD_MAX = 27.0
THRESHOLD_MIN = 20.0

relay = Pin(RELAY_PIN, Pin.OUT)
relay.value(1) 
 
def connect_and_subscribe():
  global client_id, mqtt_server
  client = MQTTClient(client_id, mqtt_server, port=1883, keepalive=60)
  client.connect()
  print('Connected to %s MQTT broker' % mqtt_server)
  return client

def restart_and_reconnect():
  print('Failed to connect to MQTT broker. Reconnecting...')
  time.sleep(10)
  
  machine.reset()

try:
  client = connect_and_subscribe()
except OSError as e:
  restart_and_reconnect()
print('deployed version1')
while True:
    try:
        if (time.time() - last_message) > message_interval:
            sensor.measure()
            
            payload = ujson.dumps({
                "temperature": sensor.temperature(),
                "humidity": sensor.humidity(),
            })
            
            if sensor.temperature()<= THRESHOLD_MAX and sensor.temperature() >= THRESHOLD_MIN:
                relay.value(1)
                #time.sleep(60)
                #print("max")
            elif sensor.temperature() < THRESHOLD_MIN:
                relay.value(1)
            else: relay.value(0)
            #print("mitte")
            #time.sleep(60)
            
            client.publish(topic_pub, payload)
            print("Gesendet:", payload)
            last_message = time.time()
    except OSError as e:
        restart_and_reconnect()

