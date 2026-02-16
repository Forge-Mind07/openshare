import tempfile
import os
from nudenet import NudeDetector
from scans.config import NSFW_THRESHOLD


detector = NudeDetector()


def scan(image_bytes: bytes) -> dict:
    """
    Scans image for NSFW content.
    Returns standardized scanner response.
    """

    # Create temporary file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as temp:
        temp.write(image_bytes)
        temp_path = temp.name

    try:
        detections = detector.detect(temp_path)

        max_score = 0.0
        is_nsfw = False

        for item in detections:
            score = item.get("score", 0)

            if score > NSFW_THRESHOLD:
                is_nsfw = True
                max_score = max(max_score, score)

        return {
            "status": "nsfw_detected" if is_nsfw else "clean",
            "score": int(max_score * 100)  # convert to 0-100 scale
        }

    finally:
        # Clean up temp file
        os.remove(temp_path)
