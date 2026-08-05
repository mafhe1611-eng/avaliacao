from django.db import models

class Membros(models.Model):

    nome_completo = models.CharField(max_length=255)
    email = models.CharField(max_length=255)
    telefone = models.IntegerField(null=True, blank=True)
    data_cadastro = models.DateField(null=True, blank=True)
    situacao = models.BooleanField(default=True)

def __str__(self):
    return f"{self.nome_completo}"