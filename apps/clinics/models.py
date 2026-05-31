from django.db import models


class Clinic(models.Model):
    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    phone = models.CharField(max_length=25, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.name
