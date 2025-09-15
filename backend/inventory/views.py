from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Category, Unit, Item, InventoryActivity
from .serializers import CategorySerializer, UnitSerializer, ItemSerializer, InventoryActivitySerializer

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class UnitViewSet(viewsets.ModelViewSet):
    queryset = Unit.objects.all()
    serializer_class = UnitSerializer

class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all()
    serializer_class = ItemSerializer
    permission_classes = [IsAuthenticated] 

    def perform_create(self, serializer):
        item = serializer.save()
        InventoryActivity.objects.create(
            item=item,
            action="ADD",
            quantity=item.currentStock,
            user=getattr(self.request, 'user', None)
        )

    def perform_update(self, serializer):
        old_item = self.get_object()
        old_stock = old_item.currentStock
        item = serializer.save()
        diff = item.currentStock - old_stock
        InventoryActivity.objects.create(
            item=item,
            action="UPDATE",
            quantity=diff,
            user=getattr(self.request, 'user', None)
        )

    def perform_destroy(self, instance):
        InventoryActivity.objects.create(
            item=instance,
            action="DELETE",
            quantity=instance.currentStock,
            user=getattr(self.request, 'user', None)
        )
        instance.delete()

class InventoryActivityViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = InventoryActivity.objects.all().order_by("-timestamp")
    serializer_class = InventoryActivitySerializer
