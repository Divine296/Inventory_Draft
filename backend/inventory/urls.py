from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, UnitViewSet, ItemViewSet, InventoryActivityViewSet

router = DefaultRouter()
router.register(r'categories', CategoryViewSet)
router.register(r'units', UnitViewSet)
router.register(r'items', ItemViewSet)
router.register(r'activities', InventoryActivityViewSet, basename='activities')

urlpatterns = [
    path('', include(router.urls)),
]
