from django.db import models

class Produto(models.Model):
    nome = models.CharField(max_length=100)
    quantidade = models.IntegerField()
    preco = models.DecimalField(max_digits=8, decimal_places=2)

    def total_estoque(self):
        return self.quantidade * self.preco

    def __str__(self):
        return self.nome
