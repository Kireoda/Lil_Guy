from creature import LilGuyCreature
from sensors import LilGuySensors


def main():
    creature = LilGuyCreature()
    sensors = LilGuySensors(creature)
    sensors.start()


if __name__ == "__main__":
    main()
