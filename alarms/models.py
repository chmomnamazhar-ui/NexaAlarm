from django.db import models


class Alarm(models.Model):
    label = models.CharField(max_length=100, default="Alarm")

    time = models.TimeField()

    is_active = models.BooleanField(default=True)

    repeat_monday = models.BooleanField(default=False)
    repeat_tuesday = models.BooleanField(default=False)
    repeat_wednesday = models.BooleanField(default=False)
    repeat_thursday = models.BooleanField(default=False)
    repeat_friday = models.BooleanField(default=False)
    repeat_saturday = models.BooleanField(default=False)
    repeat_sunday = models.BooleanField(default=False)

    snooze = models.IntegerField(default=5)

    ringtone = models.CharField(
        max_length=100,
        default="default.mp3"
    )

    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["time"]

    def __str__(self):
        return f"{self.label} ({self.time})"