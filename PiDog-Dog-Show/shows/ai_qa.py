"""
PiDog Final Show
Voice-enabled AI Question and Answer Demonstration.
"""

import os
import sys

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from pidog_controller import PiDogController
from ai.ollama_brain import ask_pidog
from audio.speech_input import listen_and_transcribe
from vision.object_detector import ObjectDetector




def dispatch_voice_command(dog, text):
    """Map recognized phrases to a fixed set of safe PiDog actions."""

    normalized = text.lower().strip()
    for char in "!?.,;:":
        normalized = normalized.replace(char, "")
    normalized = normalized.strip()

    prefixes = ("hey pidog ", "pidog ", "please ", "can you ",
                "could you ", "show me ", "give me ", "do ")

    changed = True
    while changed:
        changed = False
        for prefix in prefixes:
            if normalized.startswith(prefix):
                normalized = normalized[len(prefix):].strip()
                changed = True
                break

    commands = {
        "forward": ("forward", "Walking forward."),
        "go forward": ("forward", "Walking forward."),
        "walk forward": ("forward", "Walking forward."),
        "backward": ("backward", "Moving backward."),
        "go backward": ("backward", "Moving backward."),
        "walk backward": ("backward", "Moving backward."),
        "turn left": ("turn_left", "Turning left."),
        "left": ("turn_left", "Turning left."),
        "turn right": ("turn_right", "Turning right."),
        "right": ("turn_right", "Turning right."),
        "sit": ("sit", "Sitting down."),
        "sit down": ("sit", "Sitting down."),
        "stand": ("stand", "Standing up."),
        "stand up": ("stand", "Standing up."),
        "lie down": ("lie_down", "Lying down."),
        "a high five": ("high_five", "High five!"),
        "high five": ("high_five", "Here's my paw!"),
        "high five me": ("high_five", "Here's my paw!"),
        "shake hands": ("hand_shake", "Let's shake hands."),
        "handshake": ("hand_shake", "Let's shake hands."),
        "bark": ("bark", "Woof woof!"),
        "howl": ("howl", "Time for a howl."),
        "howling": ("howl", "Time for a howl."),
        "scratch": ("scratch", "Let me scratch that itch."),
        "a push up": ("push_up", "Time for a push-up."),
        "push up": ("push_up", "Time for a push-up."),
        "push ups": ("push_up", "Time for a push-up."),
        "stretch": ("stretch", "Let's stretch."),
        "shake head": ("shake_head", "Shaking my head."),
        "shake your head": ("shake_head", "Shaking my head."),
        "wag tail": ("wag_tail", "Happy tail wagging."),
        "wag your tail": ("wag_tail", "Happy tail wagging.")
    }

    selected = commands.get(normalized)
    if selected is None:
        return False

    action_name, response = selected
    actions = {
        "forward": lambda: dog.forward(steps=1, speed=75),
        "backward": lambda: dog.backward(steps=1, speed=75),
        "turn_left": lambda: dog.turn_left(steps=1, speed=75),
        "turn_right": lambda: dog.turn_right(steps=1, speed=75),
        "sit": dog.sit,
        "stand": dog.stand,
        "lie_down": dog.lie_down,
        "high_five": dog.high_five,
        "hand_shake": dog.hand_shake,
        "bark": dog.bark,
        "howl": dog.howl,
        "scratch": dog.scratch,
        "push_up": lambda: dog.push_up(speed=75, repetitions=1),
        "stretch": dog.stretch,
        "shake_head": dog.shake_head,
        "wag_tail": lambda: dog.wag_tail(count=2, speed=75)
    }

    dog.set_light("green", bps=2)
    dog.speak(response)

    try:
        result = actions[action_name]()
        if result is False:
            dog.speak("Sorry, that action could not be completed.")
    except Exception as error:
        print(f"Command execution error: {error}")
        dog.speak("Sorry, I could not complete that action.")

    return True

def run_ai_qa(dog):

    print("\n" + "=" * 60)
    print("PIDOG AI VISION ASSISTANT")
    print("=" * 60)

    dog.set_light("blue", bps=2)

    dog.speak(
        "Welcome to my voice-powered artificial intelligence demonstration."
    )
    dog.speak(
        "I can listen to your questions and look at my surroundings "
        "using my camera."
    )
    dog.speak(
        "Please speak clearly when my blue light is on."
    )
    dog.speak(
        "You can also type a question if needed."
    )

    print("\\nLoading my camera vision system...")
    detector = None

    try:
        detector = ObjectDetector()
        print("Camera vision system ready.")
    except Exception as error:
        print(f"Camera initialization unavailable: {error}")

    while True:

        print("\n" + "-" * 55)
        print("Choose input:")
        print("1. Speak through PiDog microphone")
        print("2. Type a question")
        print("3. Exit demonstration")

        choice = input("Your choice (1/2/3): ").strip()

        if choice == "3":
            break

        if choice == "1":

            dog.set_light("blue", bps=2)
            dog.speak("I am listening. Please ask your question.")

            dog.head_move(pitch=5, speed=65)

            question = listen_and_transcribe(duration=8)

            if not question:
                dog.set_light("red", bps=2)
                dog.speak(
                    "Sorry, I could not understand your question. "
                    "Please try again or use the keyboard."
                )
                continue

            print(f"\nRecognized question: {question}")

        elif choice == "2":

            question = input("\nType your question: ").strip()

            if not question:
                print("Please enter a question.")
                continue

        else:
            print("Please select 1, 2, or 3.")
            continue

        if question.lower().strip(" .!?") in (
            "exit", "quit", "stop", "goodbye"
        ):
            break

        if dispatch_voice_command(dog, question):
            dog.pause(0.5)
            continue

        print("\nPiDog is thinking...")
        dog.set_light("blue", bps=3)

        dog.head_move(yaw=12, speed=65)
        dog.pause(0.3)
        dog.head_move(yaw=-12, speed=65)
        dog.pause(0.3)
        dog.head_move(yaw=0, pitch=0, speed=65)

        try:
            detections = None

            if detector is not None:
                print("\\nPiDog is checking its camera...")
                detections = detector.detect_objects()

                if detector.last_error:
                    print(
                        "Camera scan failed; answering without "
                        "visual information."
                    )
                    detections = None

            answer = ask_pidog(
                question,
                detections=detections
            )

        except Exception as error:
            print(f"Vision or AI error: {error}")
            answer = "Sorry, I had a problem checking my camera or processing your question."

        print(f"\nPiDog: {answer}")

        dog.set_light("green", bps=2)
        dog.speak(answer)
        dog.wag_tail(count=2, speed=75)
        dog.pause(1)

    dog.set_light("green", bps=2)
    dog.speak("Thank you for talking with me. Goodbye!")
    dog.wag_tail(count=2, speed=75)

    print("\nPiDog AI Vision Assistant demonstration completed.")
    return True


if __name__ == "__main__":

    dog = PiDogController()

    try:
        run_ai_qa(dog)
    finally:
        dog.close()
