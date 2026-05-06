from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Analysis(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    company = models.CharField(max_length=255)
    notes = models.TextField()
    decision = models.CharField(max_length=50)
    score = models.FloatField()
    loan_limit = models.FloatField()
    interest_rate = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.company