from django.urls import path
from . import views

urlpatterns = [
    path("", views.hello),
    path("eco/<str:msg>/",views.eco),
    path("json",views.info),
    path("template/", views.template),
    path("home/", views.home, name="home"), 
    path("contato/<int:telefone>/", views.contato, name="contato"),
    path("about/", views.about, name="about"),
]