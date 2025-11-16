from django.contrib import admin
from .models import LP, Livro, JogoVideoGame

@admin.register(LP)
class LPAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'artista', 'ano', 'genero')
    search_fields = ('titulo', 'artista', 'genero')

@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'ano', 'genero', 'lido')
    list_filter = ('lido', 'genero')
    search_fields = ('titulo', 'autor')

@admin.register(JogoVideoGame)
class JogoVideoGameAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'plataforma', 'ano', 'genero', 'finalizado')
    list_filter = ('plataforma', 'finalizado')
    search_fields = ('titulo', 'plataforma', 'genero')

