
from django.contrib import admin
from .models import Jogo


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
