from django.db import models


# Create your models here.
class Task(models.Model):
    task = models.CharField(max_length=100)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Tasks"
        verbose_name_plural = "Tasks"

    def __str__(self):
        return self.task
