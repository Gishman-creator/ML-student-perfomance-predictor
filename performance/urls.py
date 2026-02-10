from django.urls import path
from .views import predict_performance

urlpatterns = [
    path('performance/', predict_performance, name='predict_performance'),
]