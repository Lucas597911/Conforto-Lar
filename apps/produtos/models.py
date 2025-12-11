from django.db import models
from apps.pedidos.models import Pedido
from django.utils.text import slugify

class Categoria(models.Model):
    nome = models.CharField(max_length=50)

    def __str__(self):
        return self.nome

class Produto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, null=True)
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    imagem = models.ImageField(upload_to='produtos/', null=True, blank=True)

    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    pedidos = models.ManyToManyField(Pedido, related_name='produtos', blank=True)

    slug = models.SlugField(unique=True, blank=True)
    ativo = models.BooleanField(default=True)

    def __str__(self):
        return self.nome

    def save(self, *args, **kwargs):
        # gerar slug automaticamente se estiver vazio
        if not self.slug:
            base_slug = slugify(self.nome)
            slug = base_slug
            counter = 1

            # se já existe, adiciona -1, -2, -3...
            while Produto.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1

            self.slug = slug

        super().save(*args, **kwargs)

    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, null=True)
    preco = models.DecimalField(max_digits=8, decimal_places=2)
    
    imagem = models.ImageField(upload_to='produtos/', null=True, blank=True)

    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)

    # relação produto ↔ pedido (N para N)
    pedidos = models.ManyToManyField(Pedido, related_name='produtos', blank=True)

    slug = models.SlugField(unique=True, blank=True)

    ativo = models.BooleanField(default=True)

    def __str__(self):
        return self.nome

class Estoque(models.Model):
    produto = models.OneToOneField(Produto, on_delete=models.CASCADE)
    quantidade = models.IntegerField()

    def __str__(self):
        return f"Estoque de {self.produto.nome}"
