from django.urls import path

from .views import (
    MenuItemCreateView,
    MenuItemDeleteView,
    MenuItemListView,
    MenuItemUpdateView,
)

urlpatterns = [
    path('', MenuItemListView.as_view(), name='item_list'),
    path('add/', MenuItemCreateView.as_view(), name='item_add'),
    path('edit/<int:pk>/', MenuItemUpdateView.as_view(), name='item_edit'),
    path('delete/<int:pk>/', MenuItemDeleteView.as_view(), name='item_delete'),
]
