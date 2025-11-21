from django.db import models
from apps.clientes.models import Cliente, Endereco

class FormaPagamento(models.Model):
    tipo = models.CharField(max_length=50)

    def __str__(self):
        return self.tipo


class Pedido(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)

    endereco = models.OneToOneField(Endereco, on_delete=models.CASCADE)
    forma_pagamento = models.OneToOneField(FormaPagamento, on_delete=models.CASCADE)

    data = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pedido #{self.id} - {self.cliente.nome}"
