from django.db import models


class Appointment(models.Model):
    SERVICE_CHOICES = (
        ("Web Development", "Web Development"),
        ("Mobile App Development", "Mobile App Development"),
        ("Brand and Marketing", "Brand and Marketing"),
        ("Full Package", "Full Package"),
    )

    name = models.CharField(max_length=150)
    email = models.EmailField()
    service = models.CharField(max_length=50, choices=SERVICE_CHOICES, default="Web Development")
    date = models.DateField()
    message = models.TextField(blank=True)
    is_responded = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("-created_at",)

    def __str__(self):
        return f"{self.name} - {self.date}"
