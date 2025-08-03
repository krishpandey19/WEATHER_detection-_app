from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),  # This maps '/' to the home view
]

