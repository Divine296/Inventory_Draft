from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Unit(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Item(models.Model):
    name = models.CharField(max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    unit = models.ForeignKey(Unit, on_delete=models.CASCADE)
    supplier = models.CharField(max_length=255)  # plain text now
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    currentStock = models.IntegerField(default=0)
    minThreshold = models.IntegerField(default=0)
    lastUpdated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class InventoryActivity(models.Model):
    ACTIONS = [
        ("ADD", "Add"),
        ("UPDATE", "Update"),
        ("DELETE", "Delete"),
    ]
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    action = models.CharField(max_length=10, choices=ACTIONS)
    quantity = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)
    user = models.CharField(max_length=255, blank=True, null=True)  # just store username or None

    def __str__(self):
        return f"{self.action} - {self.item.name}"
