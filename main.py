import dht
from machine import Pin
import ujson


sensor = dht.DHT22(Pin(4))

ventilator = Pin(16, Pin.OUT)

RELAY_PIN = 16 
THRESHOLD = 27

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
            
            if sensor.temperature()> THRESHOLD:
                relay.value(0)
            else: relay.value(1)
            
            client.publish(topic_pub, payload)
            print("Gesendet:", payload)
            last_message = time.time()
    except OSError as e:
        restart_and_reconnect()

