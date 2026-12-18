from django.contrib import admin

from .models import MenuItem


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'item_name', 'type', 'price')
    search_fields = ('item_name', 'type')
    list_filter = ('type',)
