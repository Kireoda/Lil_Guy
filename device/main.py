from dotenv import load_dotenv
from creature import LilGuyCreature
from sensors import LilGuySensors
from mqtt_client import LilGuyMQTT

load_dotenv()
def main():
    mqtt_client = LilGuyMQTT()

    creature = LilGuyCreature(mqtt_client)
    mqtt_client.set_creature(creature)
    mqtt_client.connect()

    sensors = LilGuySensors(creature)

    try:
        sensors.start()

    except KeyboardInterrupt:
        print("Stopping Lil_Guy...")

    finally:
        sensors.stop()
        creature.close()
        mqtt_client.disconnect()


if __name__ == "__main__":
    main()