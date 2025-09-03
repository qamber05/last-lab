from django import forms
from .models import Car,detail

class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = ["name"]
        
class detailForm(forms.ModelForm):
    class Meta:
        model = detail
        fields = ["car","year","model","color","tinted"]
