from django.shortcuts import render
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Car,detail
from .forms import CarForm, detailForm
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

class carListView(ListView):
    model = Car
    template_name = "Cars/car-list.html"
    context_object_name = "cars"

class carCreate(CreateView):
    model=Car
    form_class=CarForm
    template_name="Cars/car-form.html"
    success_url="/car/"


class carDetails(DeleteView):
    model = Car
    template_name = "Cars/car-detail.html"
    context_object_name = "car"
    pk_url_kwarg='car_id'
    
class carDelete(DeleteView):
    model=Car
    success_url="/car/"
    pk_url_kwarg='car_id'
    
class carUpdate(UpdateView):
    model=Car
    form_class=CarForm
    template_name="Cars/car-form.html"
    success_url="/car/"
    pk_url_kwarg='car_id'

# detail:
class detailListView(ListView):
    model = detail
    template_name = "details/detail-list.html"
    context_object_name = "details"

class detailCreate(CreateView):
    model=detail
    form_class=detailForm
    template_name="details/detail-form.html"
    success_url="/details/"


class detailDetails(DeleteView):
    model = detail
    template_name = "details/detail-detail.html"
    context_object_name = "detail"
    pk_url_kwarg='detail_id'
    
class detailDelete(DeleteView):
    model=detail
    success_url="/details/"
    pk_url_kwarg='detail_id'
    
class detailUpdate(UpdateView):
    model=detail
    form_class=detailForm
    template_name="details/detail-form.html"
    success_url="/details/"
    pk_url_kwarg='detail_id'