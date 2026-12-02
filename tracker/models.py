from django.conf import settings
from django.db import models
from django.utils import timezone


class Expense(models.Model):
    CATEGORIES = [
        ("food", "Food"),
        ("travel", "Travel"),
        ("study", "Study"),
        ("bills", "Bills"),
        ("shopping", "Shopping"),
        ("other", "Other"),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.CharField(max_length=20, choices=CATEGORIES, default="other")
    date = models.DateField(default=timezone.localdate)
    note = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering = ["-date", "-id"]

    def __str__(self):
        return f"{self.title} ({self.amount})"
