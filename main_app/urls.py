from django.urls import path
from . import views

urlpatterns = [
   path('car/', views.carListView.as_view(),name='car-list'),
   path('car/new', views.carCreate.as_view(),name='car-create'),
   path('car/<int:car_id>/', views.carDetails.as_view(),name='car-detail'),
   path('car/<int:car_id>/delete', views.carDelete.as_view(),name='car-delete'),
   path('car/<int:car_id>/edit', views.carUpdate.as_view(),name='car-update'),
   # detail:
   path('details/', views.detailListView.as_view(),name='detail-list'),
   path('details/new', views.detailCreate.as_view(),name='detail-create'),
   path('details/<int:detail_id>/', views.detailDetails.as_view(),name='detail-detail'),
   path('details/<int:detail_id>/delete', views.detailDelete.as_view(),name='detail-delete'),
   path('details/<int:detail_id>/edit', views.detailUpdate.as_view(),name='detail-update'),
   
   #  path("auth/signup",views.SignUpView.as_view(), name="signup"),
   
]
