from django.db import models

class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefone = models.CharField(max_length=20)

    def __str__(self):
        return self.nome


class Endereco(models.Model):
    rua = models.CharField(max_length=120)
    numero = models.CharField(max_length=10)
    cidade = models.CharField(max_length=80)
    estado = models.CharField(max_length=2)

    def __str__(self):
        return f"{self.rua}, {self.numero}"
