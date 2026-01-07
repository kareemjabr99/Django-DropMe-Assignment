from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings
from django.utils import timezone
from machines.models import RVM


class RecyclingActivity(models.Model):

    MATERIAL_CHOICES = [
        ('plastic', 'Plastic'),
        ('metal', 'Metal'),
        ('glass', 'Glass'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    rvm = models.ForeignKey(RVM, on_delete=models.CASCADE)

    weight_grams = models.PositiveIntegerField()
    material_type = models.CharField(max_length=10, choices=MATERIAL_CHOICES)

    points_awarded = models.PositiveIntegerField()

    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.user} , {self.material_type} , {self.weight_grams}g"
