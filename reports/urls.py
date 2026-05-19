from django.urls import path
from . import views

urlpatterns = [
    path("admin_export", views.admin_export),
    path("health", views.healthcheck),
]
