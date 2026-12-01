from django.db import models


class Heartbeat(models.Model):
    name = models.CharField(max_length=50, unique=True)
    last_run = models.DateTimeField()

    def __str__(self):
        return self.name