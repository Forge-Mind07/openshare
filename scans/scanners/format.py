from PIL import Image
import io

ALLOWED_FORMATS = {"JPEG", "PNG", "JPG"}

def scan(image_bytes: bytes):
    try:
        img = Image.open(io.BytesIO(image_bytes))
        fmt = img.format.upper()

        if fmt not in ALLOWED_FORMATS:
            return {
                "passed": False,
                "score": 20,
                "reason": f"Invalid format: {fmt}"
            }

        return {
            "passed": True,
            "score": 0,
            "reason": "Format OK"
        }

    except Exception:
        return {
            "passed": False,
            "score": 40,
            "reason": "Corrupted image"
        }
