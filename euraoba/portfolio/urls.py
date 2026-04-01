from django.urls import path
from . import views

urlpatterns = [
    path('', views.portfolio, name='home'),
    path('portfolio/', views.portfolio, name='portfolio'),
]