from django.db import models
from django.contrib.auth.models import User


class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.IntegerField()
    duration = models.CharField(max_length=50)
    image = models.ImageField(upload_to='courses/')

    def __str__(self):
        return self.title


class Enrollment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    enrolled_on = models.DateTimeField(auto_now_add=True)

    # 🔥 NEW FIELDS
    progress = models.PositiveIntegerField(default=0)  # 0–100
    is_completed = models.BooleanField(default=False)
    completed_on = models.DateTimeField(null=True, blank=True)

    def save(self, *args, **kwargs):
        """
        Auto mark course as completed when progress = 100
        """
        if self.progress >= 100:
            self.progress = 100
            self.is_completed = True

            if not self.completed_on:
                from django.utils import timezone
                self.completed_on = timezone.now()

        super().save(*args, **kwargs)

    def __str__(self):
        status = "Completed" if self.is_completed else "In Progress"
        return f"{self.user.username} - {self.course.title} ({status})"
