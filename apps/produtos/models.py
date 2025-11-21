from django.db import models
from apps.pedidos.models import Pedido


class Categoria(models.Model):
    nome = models.CharField(max_length=50)

    def __str__(self):
        return self.nome


class Produto(models.Model):
    nome = models.CharField(max_length=100)
    preco = models.DecimalField(max_digits=8, decimal_places=2)

    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)

    # relação produto ↔ pedido (N para N)
    pedidos = models.ManyToManyField(Pedido, related_name='produtos')

    def __str__(self):
        return self.nome


class Estoque(models.Model):
    produto = models.OneToOneField(Produto, on_delete=models.CASCADE)
    quantidade = models.IntegerField()

    def __str__(self):
        return f"Estoque de {self.produto.nome}"
