from django import forms
from .models import City,Experience

class CitiesForm(forms.ModelForm):
    class Meta:
        model = City
        fields = ["name", "is_expensive"]
        
class ExperienceForm(forms.ModelForm):
    class Meta:
        model = Experience
        fields = ["city", "category","cost","details"]
