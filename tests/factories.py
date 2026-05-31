import factory

from apps.inventory.models import InventoryMovement, Material, MaterialBatch, MaterialCategory


class MaterialCategoryFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = MaterialCategory

    name = factory.Sequence(lambda n: f"Categoria {n}")


class MaterialFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Material

    category = factory.SubFactory(MaterialCategoryFactory)
    name = factory.Sequence(lambda n: f"Material {n}")
    sku = factory.Sequence(lambda n: f"SKU-{n:04d}")
    minimum_stock = 5


class MaterialBatchFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = MaterialBatch

    material = factory.SubFactory(MaterialFactory)
    lot_code = factory.Sequence(lambda n: f"LOT-{n:04d}")


class InventoryMovementFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = InventoryMovement

    material = factory.SubFactory(MaterialFactory)
    movement_type = InventoryMovement.MovementType.IN
    quantity = 10
