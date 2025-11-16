from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('lps/', views.lista_lps, name='lista_lps'),
    path('lps/<int:pk>/', views.detalhe_lp, name='detalhe_lp'),

    path('livros/', views.lista_livros, name='lista_livros'),
    path('livros/<int:pk>/', views.detalhe_livro, name='detalhe_livro'),

    path('jogos/', views.lista_jogos, name='lista_jogos'),
    path('jogos/<int:pk>/', views.detalhe_jogo, name='detalhe_jogo'),
]
