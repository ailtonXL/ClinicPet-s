import pytest
from django.core.exceptions import ValidationError

from apps.inventory.models import InventoryMovement
from tests.factories import InventoryMovementFactory, MaterialFactory

pytestmark = pytest.mark.django_db


def test_material_stock_calculates_with_in_out_and_adjustment() -> None:
    material = MaterialFactory(minimum_stock=3)
    InventoryMovementFactory(material=material, movement_type=InventoryMovement.MovementType.IN, quantity=10)
    InventoryMovementFactory(material=material, movement_type=InventoryMovement.MovementType.OUT, quantity=3)
    InventoryMovementFactory(material=material, movement_type=InventoryMovement.MovementType.ADJUSTMENT, quantity=1)

    assert material.current_stock == 8
    assert material.is_below_minimum is False


def test_inventory_disallows_output_above_available_stock() -> None:
    material = MaterialFactory()
    InventoryMovementFactory(material=material, movement_type=InventoryMovement.MovementType.IN, quantity=2)

    with pytest.raises(ValidationError):
        InventoryMovementFactory(material=material, movement_type=InventoryMovement.MovementType.OUT, quantity=3)
