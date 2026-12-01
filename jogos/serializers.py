from datetime import date
from rest_framework import serializers
from .models import Jogo


class JogoSerializer(serializers.ModelSerializer):

    class Meta:
        model = Jogo

        fields = [
            'id',
            'titulo',
            'plataforma',
            'genero',
            'preco',
            'estoque',
            'lancamento',
        ]

        read_only_fields = ['id']

    def validate_preco(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "O preço do jogo deve ser maior que zero."
            )
        return value

    def validate_lancamento(self, value):
        if value < date(1970, 1, 1):
            raise serializers.ValidationError(
                "A data de lançamento não pode ser anterior a 01/01/1970."
            )
        return value