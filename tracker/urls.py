from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('delete/<int:id>/', views.delete_workout),
    path('edit/<int:id>/', views.edit_workout),
]