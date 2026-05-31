from django.db import models

from apps.pets.models import Pet


class Appointment(models.Model):
    class Status(models.TextChoices):
        SCHEDULED = "scheduled", "Agendada"
        FINISHED = "finished", "Finalizada"
        CANCELED = "canceled", "Cancelada"

    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name="appointments")
    starts_at = models.DateTimeField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.SCHEDULED)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.pet} - {self.starts_at:%d/%m/%Y %H:%M}"
