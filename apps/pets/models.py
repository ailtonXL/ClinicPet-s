from django.db import models

from apps.tutors.models import Tutor


class Pet(models.Model):
    tutor = models.ForeignKey(Tutor, on_delete=models.CASCADE, related_name="pets")
    name = models.CharField(max_length=120)
    species = models.CharField(max_length=60)
    breed = models.CharField(max_length=100, blank=True)
    birth_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.name
