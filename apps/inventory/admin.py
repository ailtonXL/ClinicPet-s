from django.contrib import admin

from .models import InventoryMovement, Material, MaterialBatch, MaterialCategory

admin.site.register(MaterialCategory)
admin.site.register(Material)
admin.site.register(MaterialBatch)
admin.site.register(InventoryMovement)
