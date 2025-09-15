from django.contrib import admin
from .models import Category, Unit, Item, InventoryActivity


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Unit)
class UnitAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "category", "unit", "currentStock", "minThreshold", "supplier", "lastUpdated")
    list_filter = ("category", "unit", "supplier")
    search_fields = ("name", "sku", "supplier")


@admin.register(InventoryActivity)
class InventoryActivityAdmin(admin.ModelAdmin):
    list_display = ("id", "item", "action", "quantity", "timestamp", "user")
    list_filter = ("action", "timestamp")
    search_fields = ("item__name", "user__username")
