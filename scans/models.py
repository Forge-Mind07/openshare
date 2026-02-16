from django.db import models


class ScanResult(models.Model):
    image_uuid = models.CharField(max_length=255, unique=True)

    scan_score = models.FloatField(default=0)
    scan_action = models.CharField(max_length=50, default="PENDING")
    scan_details = models.JSONField(null=True, blank=True)

    status = models.CharField(max_length=50, default="PENDING")
    scan_completed = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.image_uuid} - {self.scan_action}"
