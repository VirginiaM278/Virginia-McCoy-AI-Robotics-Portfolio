"""
PiDog Final Show
Ollama AI Brain - Detailed Vision Reporting
"""

import json
import urllib.request
import urllib.error
from collections import Counter


OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:1b"


def _ask_model(prompt):
    data = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=90) as response:
        result = json.loads(response.read().decode("utf-8"))

    return result.get("response", "").strip()


def ask_pidog(question, detections=None):
    vision_context = ""

    if detections is not None:
        summary = _analyze_detections(detections)

        if summary is None:
            vision_context = (
                "A camera scan completed, but no objects were detected "
                "above the detector's confidence threshold. This does not "
                "prove that the scene is empty."
            )
        else:
            lines = []
            for item in summary["detections"]:
                detail = (
                    f"- {item['label']}: "
                    f"{item['confidence_percent']}% confidence"
                )
                region = item.get("approximate_region")
                if region:
                    detail += f", approximate image region: {region}"
                lines.append(detail)

            vision_context = (
                "CURRENT CAMERA DETECTION RESULTS:\n"
                + "\n".join(lines)
                + "\nThese are model detections, not guaranteed facts. "
                "Repeated boxes may refer to the same physical object."
            )

    prompt = f"""
You are PiDog, a friendly AI-powered robotic dog.

Answer naturally in under three sentences.
Use simple English suitable for a classroom demonstration.
Do not invent objects, actions, identities, or scene details.
Only describe visual information supported by the camera detections.
If the detections do not answer the question, say what you can and
cannot determine. Do not treat missing detections as proof that
something is absent.

Camera information:
{vision_context if vision_context else "No camera information was supplied."}

User question:
{question}

PiDog's response:
"""

    try:
        answer = _ask_model(prompt)
        return answer or "Sorry, I could not generate an answer."

    except urllib.error.URLError:
        return "My local AI brain is unavailable. Please check Ollama."

    except Exception as error:
        print(f"⚠️ Ollama error: {error}")
        return "Sorry, I had a problem processing that question."


def _analyze_detections(detections):
    """Calculate factual statistics from detector results."""

    observations = []

    for item in detections:
        try:
            label = str(item.get("label", "unknown"))
            confidence = float(item.get("confidence", 0))

            if confidence > 1:
                confidence /= 100.0

            confidence = max(0.0, min(1.0, confidence))

            observation = {
                "label": label,
                "confidence_percent": round(confidence * 100)
            }

            # LiteRT SSD boxes normally use:
            # [top, left, bottom, right], normalized from 0 to 1.
            box = item.get("box")

            if isinstance(box, (list, tuple)) and len(box) == 4:
                try:
                    top, left, bottom, right = map(float, box)

                    if (
                        all(0 <= value <= 1 for value in box)
                        and bottom >= top
                        and right >= left
                    ):
                        center_x = (left + right) / 2
                        center_y = (top + bottom) / 2

                        horizontal = (
                            "left" if center_x < 0.33
                            else "right" if center_x > 0.67
                            else "center"
                        )

                        vertical = (
                            "upper" if center_y < 0.33
                            else "lower" if center_y > 0.67
                            else "middle"
                        )

                        observation["approximate_region"] = (
                            f"{vertical}-{horizontal}"
                        )

                except (TypeError, ValueError):
                    pass

            observations.append(observation)

        except (TypeError, ValueError):
            continue

    if not observations:
        return None

    confidences = [
        item["confidence_percent"] for item in observations
    ]

    counts = Counter(item["label"] for item in observations)

    summary = {
        "total_detection_boxes": len(observations),
        "category_counts": dict(counts),
        "highest_confidence_percent": max(confidences),
        "lowest_confidence_percent": min(confidences),
        "average_confidence_percent": round(
            sum(confidences) / len(confidences)
        ),
        "highest_confidence_detection": max(
            observations,
            key=lambda item: item["confidence_percent"]
        ),
        "detections": observations
    }

    return summary


def describe_detections(detections):
    """Generate a detailed, factually controlled spoken camera report."""

    if not detections:
        return "I could not identify any objects in front of me."

    summary = _analyze_detections(detections)

    if not summary:
        return "I received camera data, but could not analyze it."

    print("\n=== PIDOG VERIFIED CAMERA REPORT ===")

    total = summary["total_detection_boxes"]
    print(f"Total detection boxes: {total}")

    categories = summary["category_counts"]
    for label, count in categories.items():
        print(f"{label}: {count} detection boxes")

    print(
        f"Highest confidence: "
        f"{summary['highest_confidence_percent']}%"
    )
    print(
        f"Lowest confidence: "
        f"{summary['lowest_confidence_percent']}%"
    )
    print(
        f"Average confidence: "
        f"{summary['average_confidence_percent']}%"
    )

    # Build the spoken report directly from verified Python values.
    category_text = "; ".join(
        f"{count} {label}-labeled detection boxes"
        for label, count in categories.items()
    )

    region_groups = {}

    for item in summary["detections"]:
        region = item.get("approximate_region")
        if region:
            region_groups.setdefault(item["label"], []).append(region)

    region_text = ""

    if region_groups:
        descriptions = []

        for label, regions in region_groups.items():
            unique_regions = sorted(set(regions))
            descriptions.append(
                f"{label} detections appear in "
                + ", ".join(unique_regions)
            )

        region_text = (
            " Their approximate image regions are: "
            + "; ".join(descriptions)
            + "."
        )

    strongest = summary["highest_confidence_detection"]

    report = (
        f"Hello everyone! My AI camera scan is complete. "
        f"I recorded {total} detection boxes. "
        f"The category breakdown is: {category_text}. "
        f"Remember, multiple detection boxes can overlap or "
        f"refer to the same object, so these numbers do not "
        f"tell us how many individual objects or people are present. "
        f"My highest confidence detection was "
        f"{strongest['label']} at "
        f"{strongest['confidence_percent']} percent. "
        f"My lowest confidence was "
        f"{summary['lowest_confidence_percent']} percent, "
        f"and my average confidence was "
        f"{summary['average_confidence_percent']} percent. "
        f"Confidence scores are estimates, not guarantees."
        f"{region_text} "
        f"My LiteRT computer vision model performs object detection, "
        f"while my local Ollama AI brain powers my conversational "
        f"responses. That concludes my camera analysis!"
    )

    return report


if __name__ == "__main__":

    print("=== PIDOG DETAILED OLLAMA BRAIN TEST ===")

    sample_detections = [
        {
            "label": "person",
            "confidence": 0.83,
            "box": [0.1, 0.2, 0.8, 0.6]
        },
        {
            "label": "person",
            "confidence": 0.77,
            "box": [0.15, 0.25, 0.75, 0.65]
        },
        {
            "label": "bottle",
            "confidence": 0.68,
            "box": [0.3, 0.7, 0.8, 0.9]
        }
    ]

    print("\n" + describe_detections(sample_detections))
