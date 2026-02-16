import subprocess
import tempfile
import os


def scan(image_bytes: bytes) -> dict:
    """
    Scans file using ClamAV.

    Returns:
    {
        "infected": bool,
        "details": str,
        "score": int
    }
    """

    # Create temporary file
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(image_bytes)
        temp_path = temp_file.name

    try:
        # Run clamscan
        result = subprocess.run(
            ["clamscan", temp_path],
            capture_output=True,
            text=True
        )

        output = result.stdout

        infected = "FOUND" in output

        return {
            "infected": infected,
            "details": output.strip(),
            "score": 100 if infected else 0
        }

    finally:
        os.remove(temp_path)
