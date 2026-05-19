import paho.mqtt.client as mqtt
import time
import datetime

def on_message(client, userdata, message):
 print("message received " ,
 str(message.payload.decode("utf-8")))
 
broker_address="localhost"

print("creating new instance")
client = mqtt.Client("P1")

client.on_message=on_message

print("connecting to broker")
client.connect(broker_address, port=3333)

client.loop_start()

print("Subscribing to topic","info_waktu")
client.subscribe("info_waktu")

while True:
    print("Publishing message to topic","info_waktu")
    now = datetime.datetime.now()
    waktu = now.strftime("%Y-%m-%d %H:%M:%S")
    client.publish("info_waktu", waktu)
    time.sleep(10)
    
client.loop_forever()
