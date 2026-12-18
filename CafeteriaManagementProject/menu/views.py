from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import MenuItemForm
from .models import MenuItem


class MenuItemListView(ListView):
    model = MenuItem
    template_name = 'menu/item_list.html'
    context_object_name = 'items'


class MenuItemCreateView(CreateView):
    model = MenuItem
    form_class = MenuItemForm
    template_name = 'menu/item_form.html'
    success_url = reverse_lazy('item_list')


class MenuItemUpdateView(UpdateView):
    model = MenuItem
    form_class = MenuItemForm
    template_name = 'menu/item_form.html'
    success_url = reverse_lazy('item_list')


class MenuItemDeleteView(DeleteView):
    model = MenuItem
    template_name = 'menu/item_delete.html'
    success_url = reverse_lazy('item_list')
