from django.db import models


class Plataforma(models.Model):

    class Tipo(models.TextChoices):
        CONSOLE = 'console', 'Console'
        PC = 'pc', 'PC'
        PORTATIL = 'portatil', 'Portátil'

    nome = models.CharField(max_length=50, unique=True)
    fabricante = models.CharField(max_length=60)
    tipo = models.CharField(
        max_length=10,
        choices=Tipo.choices
    )
    ano_lancamento = models.PositiveIntegerField()

    def __str__(self):
        return self.nome

    class Meta:
        ordering = ['nome']
        verbose_name = 'Plataforma'
        verbose_name_plural = 'Plataformas'


class Jogo(models.Model):

    titulo = models.CharField(max_length=150)
    plataforma = models.ForeignKey(
        Plataforma,
        on_delete=models.PROTECT,
        related_name='jogos'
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


class Cliente(models.Model):

    nome = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    cpf = models.CharField(max_length=11, unique=True)
    telefone = models.CharField(max_length=15)

    def __str__(self):
        return self.nome

    class Meta:
        ordering = ['nome']
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'


class Pedido(models.Model):

    class Status(models.TextChoices):
        ABERTO = 'aberto', 'Aberto'
        PAGO = 'pago', 'Pago'
        ENVIADO = 'enviado', 'Enviado'
        CANCELADO = 'cancelado', 'Cancelado'

    class FormaPagamento(models.TextChoices):
        CARTAO = 'cartao', 'Cartão'
        PIX = 'pix', 'PIX'
        BOLETO = 'boleto', 'Boleto'

    data_pedido = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.ABERTO
    )
    forma_pagamento = models.CharField(
        max_length=10,
        choices=FormaPagamento.choices
    )
    valor_total = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.PROTECT,
        related_name='pedidos'
    )
    jogos = models.ManyToManyField(
        Jogo,
        related_name='pedidos'
    )

    def __str__(self):
        return f'Pedido {self.pk} - {self.cliente.nome}'

    class Meta:
        ordering = ['-data_pedido']
        verbose_name = 'Pedido'
        verbose_name_plural = 'Pedidos'