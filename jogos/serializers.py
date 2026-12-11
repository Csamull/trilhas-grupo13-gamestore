from datetime import date

from rest_framework import serializers

from .models import Cliente, Jogo, Plataforma


class PlataformaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plataforma
        fields = [
            "id",
            "nome",
            "fabricante",
            "tipo",
            "ano_lancamento",
        ]
        read_only_fields = ["id"]


class JogoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Jogo
        fields = [
            "id",
            "titulo",
            "plataforma",
            "genero",
            "preco",
            "estoque",
            "lancamento",
        ]
        read_only_fields = ["id"]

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

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = ["id", "nome", "email", "cpf", "telefone"]
        read_only_fields = ["id"]

    def validate_cpf(self, value):
        if len(value) != 11 or not value.isdigit():
            raise serializers.ValidationError(
                "O CPF deve conter exatamente 11 números, sem pontuação."
            )
        return value


class DescontoSerializer(serializers.Serializer):
    percentual = serializers.IntegerField(
        min_value=1,
        max_value=90,
        error_messages={
    'min_value': 'O desconto deve ser de pelo menos 1%%.',
    'max_value': 'O desconto não pode ultrapassar 90%%.',
    'invalid': 'Informe um percentual válido.'
}
    )
