from datetime import date

from rest_framework import serializers

from .models import Cliente, Jogo, Pedido, Plataforma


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
    plataforma = serializers.PrimaryKeyRelatedField(
        queryset=Plataforma.objects.all(),
        error_messages={
            "does_not_exist": "A plataforma informada não existe.",
            "incorrect_type": "Informe o ID numérico de uma plataforma.",
        },
    )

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


class PedidoSerializer(serializers.ModelSerializer):
    cliente = serializers.PrimaryKeyRelatedField(
        queryset=Cliente.objects.all(),
        error_messages={
            "does_not_exist": "O cliente informado não existe.",
            "incorrect_type": "Informe o ID numérico de um cliente.",
        },
    )
    jogos = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Jogo.objects.all(),
        allow_empty=False,
        error_messages={
            "does_not_exist": "Um dos jogos informados não existe.",
            "incorrect_type": "Informe IDs numéricos para os jogos.",
            "empty": "O pedido deve conter pelo menos um jogo.",
        },
    )

    class Meta:
        model = Pedido
        fields = [
            "id",
            "data_pedido",
            "status",
            "forma_pagamento",
            "valor_total",
            "cliente",
            "jogos",
        ]
        read_only_fields = ["id", "data_pedido"]

    def validate_valor_total(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "O valor total do pedido deve ser maior que zero."
            )
        return value


class DescontoSerializer(serializers.Serializer):
    percentual = serializers.IntegerField(
        min_value=1,
        max_value=90,
        error_messages={
            "min_value": "O desconto deve ser de pelo menos 1%%.",
            "max_value": "O desconto não pode ultrapassar 90%%.",
            "invalid": "Informe um percentual inteiro válido.",
        },
    )
