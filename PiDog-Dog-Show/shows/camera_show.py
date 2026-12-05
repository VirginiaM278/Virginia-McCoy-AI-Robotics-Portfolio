"""
PiDog Final Show
AI Camera Recognition Show

Camera -> LiteRT Vision -> Ollama -> PiDog Speech

The robot remains stationary during this demonstration.
"""

import os
import sys

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from vision.object_detector import ObjectDetector
from ai.ollama_brain import describe_detections


def run_camera_show(dog):

    print("\n" + "=" * 60)
    print("PIDOG AI CAMERA RECOGNITION SHOW")
    print("=" * 60)

    # Keep PiDog stationary.
    dog.set_light("blue", bps=2)

    dog.speak(
        "Hello everyone. I am PiDog. "
        "I am going to use my artificial intelligence "
        "camera to recognize objects."
    )

    dog.pause(1)

    # -----------------------------------------------
    # CAMERA AND OBJECT DETECTION
    # -----------------------------------------------

    print("\nInitializing computer vision...")

    try:
        detector = ObjectDetector()
        detections = detector.detect_objects()

    except Exception as error:
        print(f"Camera initialization error: {error}")
        detections = []

    # -----------------------------------------------
    # NO OBJECT DETECTED
    # -----------------------------------------------

    if not detections:

        dog.set_light("red", bps=2)

        response = (
            "I could not identify any objects this time. "
            "Let us try again."
        )

        print(f"\nPiDog: {response}")
        dog.speak(response)

        dog.set_light("blue", bps=2)

        return []

    # -----------------------------------------------
    # DISPLAY DETECTION RESULTS
    # -----------------------------------------------

    print("\n=== COMPUTER VISION RESULTS ===")

    for item in detections:
        print(
            f"{item['label']} - "
            f"{item['confidence']:.0%} confidence"
        )

    dog.set_light("green", bps=2)

    # -----------------------------------------------
    # OLLAMA AI INTERPRETATION
    # -----------------------------------------------

    print("\nSending camera results to local Ollama AI...")

    response = describe_detections(detections)

    print("\n=== PIDOG AI RESPONSE ===")
    print(response)

    # -----------------------------------------------
    # SPEECH
    # -----------------------------------------------

    dog.speak(response)

    dog.pause(1)

    dog.speak(
        "That concludes my artificial intelligence "
        "and computer vision demonstration."
    )

    dog.set_light("green", bps=2)

    print("\nCamera recognition show completed.")

    return detections


if __name__ == "__main__":

    from pidog_controller import PiDogController

    dog = PiDogController()

    try:
        run_camera_show(dog)

    finally:
        dog.close()
