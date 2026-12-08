from creature import LilGuyCreature
from sensors import LilGuySensors
from mqtt_client import LilGuyMQTT
from dotenv import load_dotenv

load_dotenv()
def main():
    mqtt_client = LilGuyMQTT()
    mqtt_client.connect()
    creature = LilGuyCreature(mqtt_client)
    sensors = LilGuySensors(creature)

    try:
        sensors.start()

    except KeyboardInterrupt:
        print("Stopping Lil_Guy...")

    finally:
        mqtt_client.disconnect()


if __name__ == "__main__":
    main()