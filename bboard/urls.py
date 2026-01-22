from django.urls import path
from . import views

urlpatterns = [
    path('setup_user/', views.setup_user, name='setup_user'),
]




