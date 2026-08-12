import dht
from machine import Pin
import ujson

sensor = dht.DHT22(Pin(4))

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
                #"counter": counter
            })
            client.publish(topic_pub, payload)
            print("Gesendet:", payload)
            last_message = time.time()
            #counter += 1
    except OSError as e:
        restart_and_reconnect()
