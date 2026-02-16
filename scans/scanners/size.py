def scan(image_bytes: bytes):
    size_in_bytes = len(image_bytes)

    max_size = 5 * 1024 * 1024  # 5MB

    if size_in_bytes > max_size:
        return {
            "status": "too_large",
            "score": 40
        }

    return {
        "status": "ok",
        "score": 0
    }
