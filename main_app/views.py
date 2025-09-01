from django.shortcuts import render
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import City,Experience
from .forms import CitiesForm, ExperienceForm
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic import FormView
from django.contrib.auth.models import User

class SignUpView(CreateView):
    model=User
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = reverse_lazy("login")  # or your home


# Create your views here.

class cityListView(ListView):
    model = City
    template_name = "Cities/city-list.html"
    context_object_name = "cities"

class cityCreate(CreateView):
    model=City
    form_class=CitiesForm
    template_name="Cities/city-form.html"
    success_url="/cities/"


class cityDetails(DeleteView):
    model = City
    template_name = "Cities/city-detail.html"
    context_object_name = "city"
    pk_url_kwarg='city_id'
    
    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        experiences = Experience.objects.filter(city=self.object)
        ctx['experiences'] = experiences
        return ctx
    
class cityDelete(DeleteView):
    model=City
    success_url="/cities/"
    pk_url_kwarg='city_id'
    
class cityUpdate(UpdateView):
    model=City
    form_class=CitiesForm
    template_name="Cities/city-form.html"
    success_url="/cities/"
    pk_url_kwarg='city_id'

# Experience:
class experienceListView(ListView):
    model = Experience
    template_name = "Experiences/experince-list.html"
    context_object_name = "experiences"

class experienceCreate(CreateView):
    model=Experience
    form_class=ExperienceForm
    template_name="Experiences/experience-form.html"
    success_url="/experiences/"


class experienceDetails(DeleteView):
    model = Experience
    template_name = "Experiences/experience-detail.html"
    context_object_name = "experience"
    pk_url_kwarg='experience_id'
    
class experienceDelete(DeleteView):
    model=Experience
    success_url="/experiences/"
    pk_url_kwarg='experience_id'
    
class experienceUpdate(UpdateView):
    model=Experience
    form_class=ExperienceForm
    template_name="Experiences/experience-form.html"
    success_url="/experiences/"
    pk_url_kwarg='experience_id'