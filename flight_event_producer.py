from google.cloud import pubsub_v1
import json, time, random
import config


PROJECT_ID = config.PROJECT_ID
TOPIC_ID = config.TOPIC_ID

publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(PROJECT_ID, TOPIC_ID)

print("Publishing messages to:", topic_path)

while True:
    event = {
        "flight_id": "AI" + str(random.randint(100,999)),
        "airline": random.choice(["Air India","Indigo","Akasa","Air Malaysia"]),
        "origin": random.choice(["DEL","HYD","BLR","CHN","KOL","MUM"]),
        "destination": random.choice(["NY","MLY","SGN","LDN","MOS","FRN"]),
        "event_type": random.choice(["ON_TIME","DELAYED"]),
        "delay_minutes": random.randint(0,60),
        "event_ts": time.strftime("%Y-%m-%dT%H:%M:%SZ")
    }

    future = publisher.publish(topic_path,json.dumps(event).encode("utf-8"))

    print("Published:", event)
    future.result()   
    time.sleep(1)


