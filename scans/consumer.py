from scans.main import run_scans
from scans.repository import create_scan_record, update_scan_result


def process(image_uuid: str):
    # Create initial DB record
    create_scan_record(image_uuid)

    # Run scans
    result = run_scans(image_uuid)

    # Update DB
    update_scan_result(image_uuid, result)

    return result
