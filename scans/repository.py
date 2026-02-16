from django.utils import timezone
from scans.models import ScanResult


def create_scan_record(image_uuid: str) -> ScanResult:
    """
    Create initial scan record when scan starts
    """
    return ScanResult.objects.create(
        image_uuid=image_uuid,
        status="PENDING",
        scan_completed=False
    )


def update_scan_result(image_uuid: str, scan_result: dict) -> ScanResult:
    """
    Update scan record after scanning is complete
    """

    obj = ScanResult.objects.filter(image_uuid=image_uuid).first()

    if not obj:
        raise ValueError(f"Scan record not found for {image_uuid}")

    obj.scan_score = scan_result.get("total_score", 0)
    obj.scan_action = scan_result.get("action", "UNKNOWN")
    obj.scan_details = scan_result
    obj.scan_completed = True
    obj.status = "COMPLETED"
    obj.completed_at = timezone.now()

    obj.save()

    return obj
