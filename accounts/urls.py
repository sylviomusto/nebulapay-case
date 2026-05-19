from django.urls import path

from . import views

urlpatterns = [
    path("login", views.login_view),
    path("password/reset/request", views.request_reset),
    path("password/reset/confirm", views.confirm_reset),
    path("whoami", views.whoami),
]
