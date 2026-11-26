from django.conf import settings
from django.db import models


class Resource(models.Model):
    title = models.CharField(max_length=180)
    description = models.TextField()
    url = models.URLField()
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="shared_resources")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
