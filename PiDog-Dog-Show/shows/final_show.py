"""
PiDog Final AI & Robotics Show
Master Show Controller

Connects:
1. Introduction
2. Pokemon Performance
3. Camera Object Recognition
4. AI Question and Answer
5. Grand Conclusion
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


# =================================================
# IMPORT SHOWS
# =================================================

from shows.introduction import run_introduction
from shows.pokemon_show import run_pokemon_show
from shows.camera_show import run_camera_show
from shows.ai_qa import run_ai_qa
from shows.conclusion import run_conclusion


# =================================================
# DISPLAY MENU
# =================================================

def show_menu():

    print("\n" + "=" * 60)
    print("🐶 PIDOG FINAL AI & ROBOTICS SHOW")
    print("=" * 60)

    print("\n1. Run Complete Final Show")
    print("2. Introduction")
    print("3. Pokemon Performance")
    print("4. Camera Object Recognition")
    print("5. AI Question & Answer")
    print("6. Grand Conclusion")
    print("7. Exit")


# =================================================
# COMPLETE FINAL SHOW
# =================================================

def run_complete_show(dog):

    print("\n" + "=" * 60)
    print("🚀 STARTING COMPLETE PIDOG FINAL SHOW")
    print("=" * 60)

    input(
        "\nPress ENTER to start the Introduction..."
    )

    run_introduction(dog)

    input(
        "\nPress ENTER to start the Pokemon Performance..."
    )

    run_pokemon_show(dog)

    input(
        "\nPress ENTER to start Camera Recognition..."
    )

    run_camera_show(dog)

    input(
        "\nPress ENTER to start AI Question & Answer..."
    )

    run_ai_qa(dog)

    input(
        "\nPress ENTER for the Grand Conclusion..."
    )

    run_conclusion(dog)

    print("\n" + "=" * 60)
    print("🎉 COMPLETE PIDOG FINAL SHOW FINISHED!")
    print("=" * 60)


# =================================================
# MASTER MENU LOOP
# =================================================

def run_final_show(dog):

    while True:

        show_menu()

        choice = input(
            "\nSelect an option (1-7): "
        ).strip()

        # ---------------------------------------------
        # COMPLETE SHOW
        # ---------------------------------------------

        if choice == "1":

            run_complete_show(dog)

        # ---------------------------------------------
        # INTRODUCTION
        # ---------------------------------------------

        elif choice == "2":

            run_introduction(dog)

        # ---------------------------------------------
        # POKEMON SHOW
        # ---------------------------------------------

        elif choice == "3":

            run_pokemon_show(dog)

        # ---------------------------------------------
        # CAMERA SHOW
        # ---------------------------------------------

        elif choice == "4":

            run_camera_show(dog)

        # ---------------------------------------------
        # AI Q&A
        # ---------------------------------------------

        elif choice == "5":

            run_ai_qa(dog)

        # ---------------------------------------------
        # CONCLUSION
        # ---------------------------------------------

        elif choice == "6":

            run_conclusion(dog)

        # ---------------------------------------------
        # EXIT
        # ---------------------------------------------

        elif choice == "7":

            print(
                "\n🐶 PiDog Final Show is shutting down."
            )

            break

        # ---------------------------------------------
        # INVALID INPUT
        # ---------------------------------------------

        else:

            print(
                "\n⚠️ Invalid choice. Please select 1-7."
            )


# =================================================
# INDIVIDUAL TEST
# =================================================

if __name__ == "__main__":

    from pidog_controller import PiDogController

    dog = PiDogController()

    try:

        run_final_show(dog)

    finally:

        dog.close()