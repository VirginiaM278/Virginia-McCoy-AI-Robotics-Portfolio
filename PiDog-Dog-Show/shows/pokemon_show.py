"""
PiDog Final Show - Pokemon Dance Performance v2
Safer choreography with tested body bouncing.
"""

import os
import sys

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from pidog_controller import PiDogController
from audio.music_player import MusicPlayer


def bounce_cycle(dog, cycle):
    """Pokemon choreography: bounce, walk, bark, and celebrate."""

    if cycle in (3, 4, 5):
        print(f"Pokemon walk forward and bark - cycle {cycle}")
        dog.action("forward", speed=95)
        dog.action("head_bark", speed=35)
        dog.speak("Woof woof!")
        return

    if cycle in (6, 7):
        print(f"Pokemon walk backward - cycle {cycle}")
        dog.action("backward", speed=95)
        dog.speak("Woohoo!")
        return

    print(f"Pokemon bounce {cycle}")
    dog.action("half_sit", speed=35)
    dog.pause(0.35)
    dog.stand(speed=35)
    dog.pause(0.35)


def head_dance(dog, speed=65):
    """Gentle alternating head movement."""

    dog.head_move(yaw=12, pitch=4, speed=speed)
    dog.pause(0.3)

    dog.head_move(yaw=-12, pitch=4, speed=speed)
    dog.pause(0.3)

    dog.head_move(yaw=0, pitch=0, speed=speed)


def run_pokemon_show(dog):

    print("\n" + "=" * 60)
    print("POKEMON DANCE PERFORMANCE - VERSION 2")
    print("=" * 60)

    music = MusicPlayer()

    try:
        # OPENING

        print("\nOPENING")

        dog.set_light("yellow", bps=2)
        dog.speak("Get ready for my Pokemon performance!")

        dog.stand(speed=50)
        dog.speak("Let's dance!")

        music_file = os.path.join(
            PROJECT_ROOT, "music", "pokemon_song.wav"
        )

        print("\nMUSIC STARTED!")
        music.play(music_file)

        # SECTION 1 - WAKE UP

        print("\nSECTION 1: WAKE UP")

        dog.set_light("blue", bps=3)

        head_dance(dog, speed=65)
        dog.wag_tail(count=2, speed=65)

        # SECTION 2 - MAIN BOUNCE DANCE

        print("\nSECTION 2: MAIN BOUNCE DANCE")

        dog.set_light("yellow", bps=3)

        cycle = 0

        while music.is_playing() and music.remaining() > 12:
            cycle += 1

            bounce_cycle(dog, cycle)
            head_dance(dog, speed=65)

            if cycle % 2 == 0:
                dog.wag_tail(count=1, speed=60)

        # SECTION 3 - FINAL CHARACTER MOMENT

        print("\nSECTION 3: FINAL DANCE")

        dog.set_light("blue", bps=3)

        dog.head_move(yaw=15, pitch=5, speed=60)
        dog.wag_tail(count=2, speed=65)

        dog.head_move(yaw=-15, pitch=5, speed=60)
        dog.wag_tail(count=2, speed=65)

        dog.head_move(yaw=0, pitch=0, speed=60)

        # WAIT FOR FINALE

        if music.is_playing():
            music.wait_until_remaining(8)

        # GRAND FINALE

        print("\nGRAND FINALE!")

        dog.set_light("yellow", bps=3)
        dog.speak("Here comes my final move!")

        dog.action("half_sit", speed=35)
        dog.stand(speed=35)

        dog.wag_tail(count=3, speed=65)

        # FINISH SOUNDTRACK

        music.wait_until_finished()

        # ENDING

        print("\nMUSIC FINISHED!")

        dog.set_light("green", bps=2)

        dog.speak(
            "Thank you for watching my Pokemon performance!"
        )

        dog.lie_down(speed=60)

        print("\nPOKEMON PERFORMANCE COMPLETE!")

    finally:
        music.stop()


if __name__ == "__main__":

    dog = PiDogController()

    try:
        run_pokemon_show(dog)
    finally:
        dog.close()
