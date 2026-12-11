
from django.contrib import admin
from .models import Jogo, Plataforma, Cliente, Pedido


@admin.register(Plataforma)
class PlataformaAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'nome',
        'fabricante',
        'tipo',
        'ano_lancamento',
    )

    list_filter = (
        'tipo',
        'fabricante',
    )

    search_fields = (
        'nome',
        'fabricante',
    )


@admin.register(Jogo)
class JogoAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'titulo',
        'plataforma',
        'genero',
        'preco',
        'estoque',
        'lancamento',
    )

    list_filter = (
        'plataforma',
        'genero',
    )

    search_fields = (
        'titulo',
        'genero',
    )


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'nome',
        'email',
        'cpf',
        'telefone',
    )

    search_fields = (
        'nome',
        'email',
        'cpf',
    )


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'cliente',
        'data_pedido',
        'status',
        'forma_pagamento',
        'valor_total',
    )

    list_filter = (
        'status',
        'forma_pagamento',
        'data_pedido',
    )

    search_fields = (
        'cliente__nome',
        'cliente__email',
    )
