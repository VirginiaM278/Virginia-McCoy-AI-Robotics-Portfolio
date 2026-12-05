"""
PiDog Final AI & Robotics Show
Main Application Entry Point
"""

from pidog_controller import PiDogController
from shows.final_show import run_final_show


def main():

    print("\n" + "=" * 60)
    print("🐶 STARTING PIDOG FINAL AI & ROBOTICS SHOW")
    print("=" * 60)

    dog = PiDogController()

    try:

        # Start the master show menu
        run_final_show(dog)

    except KeyboardInterrupt:

        print(
            "\n\n⚠️ PiDog show stopped by user."
        )

    except Exception as error:

        print(
            f"\n⚠️ Application error: {error}"
        )

    finally:

        # Always safely close PiDog
        dog.close()

        print(
            "\n👋 PiDog application closed safely."
        )


if __name__ == "__main__":

    main()