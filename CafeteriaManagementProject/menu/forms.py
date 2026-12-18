from django import forms

from .models import MenuItem


class MenuItemForm(forms.ModelForm):
    """Bootstrap-styled ModelForm for creating and updating menu items."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['type'].choices = [
            ('', 'Select Type'),
            *MenuItem.ItemType.choices,
        ]

    class Meta:
        model = MenuItem
        fields = ['item_name', 'type', 'price']
        labels = {
            'item_name': 'Item Name',
            'type': 'Type',
            'price': 'Price',
        }
        widgets = {
            'item_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'e.g., Cappuccino',
                }
            ),
            'type': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'price': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.01',
                    'min': '0',
                    'placeholder': 'e.g., 4.50',
                }
            ),
        }
