from django.urls import path
from . import views

urlpatterns = [
   path('cities/', views.cityListView.as_view(),name='city-list'),
   path('cities/new', views.cityCreate.as_view(),name='city-create'),
   path('cities/<int:city_id>/', views.cityDetails.as_view(),name='city-detail'),
   path('cities/<int:city_id>/delete', views.cityDelete.as_view(),name='city-delete'),
   path('cities/<int:city_id>/edit', views.cityUpdate.as_view(),name='city-update'),
#    experience:
   path('experiences/', views.experienceListView.as_view(),name='experience-list'),
   path('experiences/new', views.experienceCreate.as_view(),name='experience-create'),
   path('experiences/<int:experience_id>/', views.experienceDetails.as_view(),name='experience-detail'),
   path('experiences/<int:experience_id>/delete', views.experienceDelete.as_view(),name='experience-delete'),
   path('experiences/<int:experience_id>/edit', views.experienceUpdate.as_view(),name='experience-update'),
   
    path("auth/signup",views.SignUpView.as_view(), name="signup"),
   
]
