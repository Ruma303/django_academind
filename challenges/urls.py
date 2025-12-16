from django.urls import path
from . import views

urlpatterns = [
    path("", views.index), # /challenges/  <-- root path
    path("month/<int:month>", views.month_by_number),
    path("month/<str:month>", views.month, name="month-challenge"),
]
