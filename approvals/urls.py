from django.urls import path
from . import views

urlpatterns = [
    path("<int:approval_id>/decide", views.decide_approval_view),
]
