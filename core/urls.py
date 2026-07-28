from django.urls import path
from .views import HomeView, AboutView, contact_view

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("about/", AboutView.as_view(), name="about"),
    path("contact/", contact_view, name="contact"),
]
