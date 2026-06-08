from django.db import models

# core/unidades/models.py
# Create your models here.

class Unidade(models.Model):
    nome = models.CharField(max_length=100)
    endereco = models.CharField(max_length=100)
    bairro = models.CharField(max_length=50)
    cidade = models.CharField(max_length=50)
    estado = models.CharField(max_length=2)
    cep = models.CharField(max_length=9)
    ativa = models.BooleanField(default=True)

    def __str__(self):
        return self.nome
