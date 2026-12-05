"""
PiDog Final Show
Real-time object detection using Picamera2 and LiteRT.
"""

import time
import numpy as np
import cv2
from picamera2 import Picamera2
from ai_edge_litert.interpreter import Interpreter


MODEL_PATH = "/opt/vilib/detect.tflite"
LABEL_PATH = "/opt/vilib/coco_labels.txt"
CONFIDENCE_THRESHOLD = 0.35


class ObjectDetector:

    def __init__(self):
        print("\n📷 Initializing PiDog AI Object Detector...")

        self.interpreter = Interpreter(model_path=MODEL_PATH)
        self.interpreter.allocate_tensors()

        self.input_details = self.interpreter.get_input_details()[0]
        self.output_details = self.interpreter.get_output_details()

        with open(LABEL_PATH, "r") as file:
            self.labels = [
                line.strip().split(maxsplit=1)[-1]
                for line in file
                if line.strip()
            ]

        self.camera = None
        self.last_error = None

        print("✅ LiteRT model loaded.")
        print("✅ COCO object labels loaded.")
        print("✅ AI camera detector ready.")

    def detect_objects(self):
        """Capture one image and return detected objects."""

        print("\n📷 Capturing image with PiDog camera...")

        results = []
        self.last_error = None

        try:
            self.camera = Picamera2()

            self.camera.configure(
                self.camera.create_still_configuration(
                    main={
                        "size": (640, 480),
                        "format": "RGB888"
                    }
                )
            )

            self.camera.start()
            time.sleep(2)

            frame = self.camera.capture_array()

            image = cv2.resize(frame, (300, 300))
            image = np.expand_dims(image, axis=0)
            image = image.astype(self.input_details["dtype"])

            self.interpreter.set_tensor(
                self.input_details["index"],
                image
            )

            self.interpreter.invoke()

            boxes = self.interpreter.get_tensor(
                self.output_details[0]["index"]
            )[0]

            scores = self.interpreter.get_tensor(
                self.output_details[1]["index"]
            )[0]

            classes = self.interpreter.get_tensor(
                self.output_details[2]["index"]
            )[0]

            count = int(
                self.interpreter.get_tensor(
                    self.output_details[3]["index"]
                )[0]
            )

            count = min(count, len(scores))

            for i in range(count):

                confidence = float(scores[i])

                # This model returns confidence on a 0–100 scale.
                if confidence > 1.0:
                    confidence /= 100.0

                if confidence < CONFIDENCE_THRESHOLD:
                    continue

                class_id = int(classes[i])

                if 0 <= class_id < len(self.labels):
                    label = self.labels[class_id]
                else:
                    label = "unknown"

                results.append({
                    "label": label,
                    "confidence": confidence,
                    "class_id": class_id,
                    "box": boxes[i].tolist()
                })

            results.sort(
                key=lambda item: item["confidence"],
                reverse=True
            )

            print("\n=== PIDOG AI DETECTION RESULTS ===")

            if results:
                for item in results:
                    print(
                        f"{item['label']}: "
                        f"{item['confidence']:.0%}"
                    )
            else:
                print("No objects detected above confidence threshold.")

            return results

        except Exception as error:
            self.last_error = str(error)
            print(f"⚠️ Camera detection error: {error}")
            return []

        finally:
            if self.camera is not None:
                try:
                    self.camera.stop()
                    self.camera.close()
                except Exception:
                    pass

                self.camera = None

    def detect_object(self):
        """Return the highest-confidence detected object name."""

        results = self.detect_objects()

        if not results:
            return None

        return results[0]["label"]


if __name__ == "__main__":

    detector = ObjectDetector()

    detected_objects = detector.detect_objects()

    print("\n=== FINAL SUMMARY ===")

    if detected_objects:
        best = detected_objects[0]

        print(
            f"PiDog sees: {best['label']} "
            f"({best['confidence']:.0%} confidence)"
        )
    else:
        print("PiDog could not identify an object.")
