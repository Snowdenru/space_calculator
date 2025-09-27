from django.urls import path
from . import views

app_name = 'calculator'

urlpatterns = [
    path('', views.index, name='index'),
    path('orbit/', views.orbit_calculation, name='orbit_calculation'),
    path('payload/', views.payload_calculation, name='payload_calculation'),
    path('history/', views.request_history, name='request_history'),
]