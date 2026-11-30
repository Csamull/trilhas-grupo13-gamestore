
from django.db import models


class Jogo(models.Model):

    class Plataforma(models.TextChoices):
        PC = 'pc', 'PC'
        PS5 = 'ps5', 'PlayStation 5'
        XBOX = 'xbox', 'Xbox'
        SWITCH = 'switch', 'Nintendo Switch'

    titulo = models.CharField(max_length=150)

    plataforma = models.CharField(
        max_length=10,
        choices=Plataforma.choices
    )

    genero = models.CharField(max_length=100)

    preco = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    estoque = models.PositiveIntegerField(default=0)

    lancamento = models.DateField()

    def __str__(self):
        return self.titulo

    class Meta:
        ordering = ['titulo']
        verbose_name = 'Jogo'
        verbose_name_plural = 'Jogos'
