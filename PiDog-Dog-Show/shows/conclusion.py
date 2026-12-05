"""
PiDog Final Show
Grand Conclusion

The final section of the PiDog AI and Robotics demonstration.
"""

import os
import sys


# =================================================
# PROJECT ROOT IMPORT
# =================================================

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)


from pidog_controller import PiDogController


# =================================================
# CONCLUSION SHOW
# =================================================

def run_conclusion(dog):

    print("\n" + "=" * 60)
    print("👋 PIDOG GRAND CONCLUSION")
    print("=" * 60)

    # ---------------------------------------------
    # PREPARE FOR FINALE
    # ---------------------------------------------

    dog.set_light(
        "blue",
        bps=2
    )

    dog.speak(
        "We have now reached the end of my AI and robotics demonstration."
    )

    dog.pause(1)

    # ---------------------------------------------
    # LOOK AT AUDIENCE
    # ---------------------------------------------

    print("\n🐶 PiDog looks at the audience...")

    dog.head_move(
        yaw=20,
        pitch=5,
        speed=80
    )

    dog.pause(0.7)

    dog.head_move(
        yaw=-20,
        pitch=5,
        speed=80
    )

    dog.pause(0.7)

    dog.head_move(
        yaw=0,
        pitch=0,
        speed=80
    )

    # ---------------------------------------------
    # PROJECT SUMMARY
    # ---------------------------------------------

    dog.set_light(
        "blue",
        bps=2
    )

    dog.speak(
        "Today, I introduced myself, performed a Pokemon show, "
        "demonstrated computer vision, and answered questions using "
        "artificial intelligence."
    )

    dog.pause(1)

    # ---------------------------------------------
    # FINAL MESSAGE
    # ---------------------------------------------

    dog.set_light(
        "green",
        bps=2
    )

    dog.speak(
        "This project demonstrates how artificial intelligence, "
        "computer vision, robotics, and software can work together."
    )

    dog.pause(1)

    # ---------------------------------------------
    # THANK AUDIENCE
    # ---------------------------------------------

    dog.wag_tail(
        count=3,
        speed=100
    )

    dog.speak(
        "Thank you for watching my final project!"
    )

    dog.pause(1)

    # ---------------------------------------------
    # FINAL HIGH FIVE
    # ---------------------------------------------

    print("\n✋ GRAND FINALE!")

    dog.set_light(
        "yellow",
        bps=3
    )

    dog.speak(
        "High five!"
    )

    dog.action("head_bark", speed=85)

    dog.pause(2)

    # ---------------------------------------------
    # GOODBYE
    # ---------------------------------------------

    dog.set_light(
        "green",
        bps=2
    )

    dog.speak(
        "Goodbye everyone!"
    )

    dog.wag_tail(
        count=3,
        speed=100
    )

    dog.pause(1)

    dog.lie_down()

    print("\n✅ PiDog Final Show complete!")

    return True


# =================================================
# INDIVIDUAL TEST
# =================================================

if __name__ == "__main__":

    dog = PiDogController()

    try:

        run_conclusion(dog)

    finally:

        dog.close()