from django.db import models


class MenuItem(models.Model):
    """Represents a food or beverage item on the cafe menu."""

    class ItemType(models.TextChoices):
        BEVERAGES = 'Beverages', 'Beverages'
        SNACKS = 'Snacks', 'Snacks'
        DESSERTS = 'Desserts', 'Desserts'
        MAIN_COURSE = 'Main Course', 'Main Course'
        BAKERY = 'Bakery', 'Bakery'

    item_name = models.CharField(max_length=100)
    type = models.CharField(max_length=50, choices=ItemType.choices)
    price = models.DecimalField(max_digits=8, decimal_places=2)

    class Meta:
        ordering = ['id']

    def __str__(self):
        return self.item_name
