from django.urls import path
from . import views

urlpatterns= [
    path('', views.home, name='home'),
    path('livro', views.lista_livros, name='livro'),
]