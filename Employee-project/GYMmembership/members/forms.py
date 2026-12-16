from django import forms
from django.forms import ModelForm
from .models import Member


class MemberForm(ModelForm):
    """ModelForm for creating and editing gym members with a membership dropdown."""

    class Meta:
        model = Member
        fields = [
            'name',
            'age',
            'city',
            'membership',
        ]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'membership': forms.Select(attrs={'class': 'form-select'}),
        }
