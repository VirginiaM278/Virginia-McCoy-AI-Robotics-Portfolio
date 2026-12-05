"""
PiDog Final Show
Introduction Performance
"""

import time


def run_introduction(dog):

    print("\n" + "=" * 60)
    print("🐶 PIDOG INTRODUCTION")
    print("=" * 60)

    # Start safely
    dog.lie_down(speed=100)
    dog.pause(1)

    # PiDog wakes up
    print("\n🐶 PiDog is waking up...")

    dog.set_light(
        "blue",
        bps=2
    )

    dog.stand(
        speed=110
    )

    dog.pause(1)

    # Look around
    print("\n🐶 PiDog is looking at the audience...")

    dog.head_move(
        yaw=25,
        pitch=5,
        speed=100
    )

    dog.pause(0.5)

    dog.head_move(
        yaw=-25,
        pitch=5,
        speed=100
    )

    dog.pause(0.5)

    dog.head_move(
        yaw=0,
        pitch=0,
        speed=100
    )

    # Friendly greeting
    dog.set_light(
        "green",
        bps=2
    )

    dog.wag_tail(
        count=3,
        speed=110
    )

    # Speak to the audience
    introduction_text = (
        "Hello everyone. "
        "My name is PiDog. "
        "Welcome to my final AI and robotics show."
    )

    dog.speak(
        introduction_text
    )

    dog.pause(1)

    # Friendly ending posture
    dog.lie_down(
        speed=100
    )

    print("\n✅ Introduction complete.")



#test
if __name__ == "__main__":

    import sys
    import os

    sys.path.append(
        os.path.dirname(
            os.path.dirname(
                os.path.abspath(__file__)
            )
        )
    )

    from pidog_controller import PiDogController

    dog = PiDogController()

    run_introduction(dog)

    dog.close()