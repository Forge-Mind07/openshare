from .scanners import size, format, nsfw, virus
from .storage_client import StorageClient
from .scoring import decide_action


def run_scans(image_uuid: str):

    storage = StorageClient()

    image_bytes = storage.fetch_file(image_uuid)

    results = {
        "size": size.scan(image_bytes),
        "format": format.scan(image_bytes),
        "nsfw": nsfw.scan(image_bytes),
        "virus": virus.scan(image_bytes),
        #"relevance": relevance.scan(image_bytes),
    }

    total_score = sum(r["score"] for r in results.values())

    return {
        "image_uuid": image_uuid,
        "results": results,
        "total_score": total_score,
        "action": decide_action(total_score)
    }
