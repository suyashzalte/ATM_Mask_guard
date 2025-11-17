from django.db import models

# Create your models here.
# detection/models.py
from django.db import models

class Device(models.Model):
    name = models.CharField(max_length=100, unique=True)     # e.g., "ATM-01"
    location = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name

class Event(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    device = models.ForeignKey(Device, on_delete=models.SET_NULL, null=True, blank=True)
    label = models.CharField(max_length=20)                  # "mask" or "no_mask"
    confidence = models.FloatField()
    allowed = models.BooleanField()                          # True = allowed
    image_path = models.CharField(max_length=300, blank=True)

    class Meta:
        ordering = ['-created_at']
