from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Sum


class MaterialCategory(models.Model):
    name = models.CharField(max_length=120, unique=True)
    description = models.TextField(blank=True)

    def __str__(self) -> str:
        return self.name


class Material(models.Model):
    category = models.ForeignKey(MaterialCategory, on_delete=models.PROTECT, related_name="materials")
    name = models.CharField(max_length=150)
    sku = models.CharField(max_length=50, unique=True)
    unit = models.CharField(max_length=20, default="un")
    minimum_stock = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ("category", "name")

    @property
    def current_stock(self) -> int:
        incoming = self.movements.filter(movement_type=InventoryMovement.MovementType.IN).aggregate(
            total=Sum("quantity")
        )["total"] or 0
        outgoing = self.movements.filter(movement_type=InventoryMovement.MovementType.OUT).aggregate(
            total=Sum("quantity")
        )["total"] or 0
        adjustments = self.movements.filter(movement_type=InventoryMovement.MovementType.ADJUSTMENT).aggregate(
            total=Sum("quantity")
        )["total"] or 0
        return incoming - outgoing + adjustments

    @property
    def is_below_minimum(self) -> bool:
        return self.current_stock < self.minimum_stock

    def __str__(self) -> str:
        return self.name


class MaterialBatch(models.Model):
    material = models.ForeignKey(Material, on_delete=models.CASCADE, related_name="batches")
    lot_code = models.CharField(max_length=60)
    expiration_date = models.DateField(null=True, blank=True)

    class Meta:
        unique_together = ("material", "lot_code")

    def __str__(self) -> str:
        return f"{self.material} - {self.lot_code}"


class InventoryMovement(models.Model):
    class MovementType(models.TextChoices):
        IN = "IN", "Entrada"
        OUT = "OUT", "Saída"
        ADJUSTMENT = "ADJ", "Ajuste"

    material = models.ForeignKey(Material, on_delete=models.CASCADE, related_name="movements")
    batch = models.ForeignKey(MaterialBatch, on_delete=models.SET_NULL, related_name="movements", null=True, blank=True)
    movement_type = models.CharField(max_length=3, choices=MovementType.choices)
    quantity = models.PositiveIntegerField()
    notes = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created_at",)

    def clean(self) -> None:
        if self.quantity <= 0:
            raise ValidationError({"quantity": "A quantidade deve ser maior que zero."})
        if self.movement_type == self.MovementType.OUT:
            available = self.material.current_stock
            if self.pk:
                previous = InventoryMovement.objects.get(pk=self.pk)
                if previous.movement_type == self.MovementType.OUT:
                    available += previous.quantity
                elif previous.movement_type == self.MovementType.IN:
                    available -= previous.quantity
                elif previous.movement_type == self.MovementType.ADJUSTMENT:
                    available -= previous.quantity
            if self.quantity > available:
                raise ValidationError({"quantity": "Saída maior que estoque disponível."})

    def save(self, *args, **kwargs):
        self.full_clean()
        return super().save(*args, **kwargs)

    def __str__(self) -> str:
        return f"{self.material} - {self.get_movement_type_display()} ({self.quantity})"
