from rest_framework import serializers
from .models import Category, Unit, Item, InventoryActivity

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name"]

class UnitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Unit
        fields = ["id", "name"]

class ItemSerializer(serializers.ModelSerializer):
    category = serializers.SlugRelatedField(
        slug_field="name", queryset=Category.objects.all()
    )
    unit = serializers.SlugRelatedField(
        slug_field="name", queryset=Unit.objects.all()
    )
    supplier = serializers.CharField()  # plain text now

    class Meta:
        model = Item
        fields = [
            "id",
            "name",
            "category",
            "currentStock",
            "minThreshold",
            "unit",
            "supplier",
            "lastUpdated",
        ]

class InventoryActivitySerializer(serializers.ModelSerializer):
    item = serializers.SlugRelatedField(slug_field="name", read_only=True)

    class Meta:
        model = InventoryActivity
        fields = ["id", "item", "action", "quantity", "timestamp", "user"]
