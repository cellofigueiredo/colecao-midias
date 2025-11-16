from django.db import models

class LP(models.Model):
    titulo = models.CharField(max_length=200)
    artista = models.CharField(max_length=200)
    ano = models.PositiveIntegerField(null=True, blank=True)
    genero = models.CharField(max_length=100, blank=True)
    observacoes = models.TextField(blank=True)
    capa = models.ImageField(upload_to='capas/lps/', null=True, blank=True)

    def __str__(self):
        return f"{self.artista} - {self.titulo}"

class Livro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=200)
    ano = models.PositiveIntegerField(null=True, blank=True)
    genero = models.CharField(max_length=100, blank=True)
    lido = models.BooleanField(default=False)
    capa = models.ImageField(upload_to='capas/livros/', null=True, blank=True)

    def __str__(self):
        return self.titulo

class JogoVideoGame(models.Model):
    titulo = models.CharField(max_length=200)
    plataforma = models.CharField(max_length=100)  # Ex: PS5, Switch, PC
    ano = models.PositiveIntegerField(null=True, blank=True)
    genero = models.CharField(max_length=100, blank=True)
    finalizado = models.BooleanField(default=False)
    capa = models.ImageField(upload_to='capas/jogos/', null=True, blank=True)

    def __str__(self):
        return f"{self.titulo} ({self.plataforma})"
