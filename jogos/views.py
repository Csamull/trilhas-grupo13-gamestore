from decimal import Decimal, ROUND_HALF_UP

from django.db.models import Avg, Sum
from django.db.models.deletion import ProtectedError

from rest_framework import status
from rest_framework.decorators import action, api_view
from rest_framework.exceptions import ValidationError
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from .models import Cliente, Jogo, Pedido, Plataforma

from .serializers import (
    ClienteSerializer,
    DescontoSerializer,
    JogoSerializer,
    PedidoSerializer,
    PlataformaSerializer,
)


# Paginacao dos resultados
class JogoPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100


# Validacao de identificadores nos filtros
def validar_id(valor, campo):
    try:
        identificador = int(valor)

        if identificador <= 0:
            raise ValueError

        return identificador

    except (ValueError, TypeError):
        raise ValidationError({
            campo: "Informe um ID numerico positivo."
        })


# Tratamento de exclusoes protegidas
class ExclusaoProtegidaMixin:

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)

        except ProtectedError:
            return Response(
                {
                    "erro": (
                        "Nao e possivel excluir este registro, "
                        "pois existem registros relacionados."
                    )
                },
                status=status.HTTP_409_CONFLICT,
            )


# Filtros por plataforma e genero
def filtrar_jogos(request):
    queryset = Jogo.objects.select_related("plataforma").all()

    plataforma = request.query_params.get("plataforma")
    plataforma_id = request.query_params.get("plataforma_id")
    genero = request.query_params.get("genero")

    if plataforma_id:
        queryset = queryset.filter(
            plataforma_id=validar_id(
                plataforma_id, "plataforma_id"
            )
        )

    if plataforma:
        if plataforma.isascii() and plataforma.isdigit():
            queryset = queryset.filter(
                plataforma_id=validar_id(
                    plataforma, "plataforma"
                )
            )
        else:
            queryset = queryset.filter(
                plataforma__nome__iexact=plataforma
            )

    if genero:
        queryset = queryset.filter(
            genero__iexact=genero
        )

    return queryset


# Rota auxiliar utilizando api_view
@api_view(["GET"])
def resumo_jogos(request):
    queryset = filtrar_jogos(request)

    dados = queryset.aggregate(
        preco_medio=Avg("preco"),
        estoque_total=Sum("estoque"),
    )

    return Response(
        {
            "total_jogos": queryset.count(),
            "preco_medio": round(dados["preco_medio"] or 0, 2),
            "estoque_total": dados["estoque_total"] or 0,
        },
        status=status.HTTP_200_OK,
    )


# CRUD de jogos
class JogoViewSet(ExclusaoProtegidaMixin, ModelViewSet):
    queryset = Jogo.objects.select_related("plataforma").all()
    serializer_class = JogoSerializer
    pagination_class = JogoPagination

    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ["titulo"]
    ordering_fields = ["preco", "titulo", "lancamento"]

    def get_queryset(self):
        return filtrar_jogos(self.request)

    # Preserva o historico de jogos vinculados a pedidos
    def destroy(self, request, *args, **kwargs):
        jogo = self.get_object()

        if jogo.pedidos.exists():
            return Response(
                {
                    "erro": (
                        "Nao e possivel excluir um jogo "
                        "vinculado a pedidos."
                    )
                },
                status=status.HTTP_409_CONFLICT,
            )

        return super().destroy(request, *args, **kwargs)

    # Regra de negocio para aplicacao de desconto
    @action(detail=True, methods=["post"], url_path="aplicar_desconto")
    def aplicar_desconto(self, request, pk=None):
        jogo = self.get_object()
        serializer = DescontoSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                {
                    "erro": "Percentual de desconto inválido.",
                    "detalhes": serializer.errors,
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        percentual = Decimal(
            str(serializer.validated_data["percentual"])
        )

        if percentual < Decimal("1") or percentual > Decimal("90"):
            return Response(
                {
                    "erro": (
                        "O percentual de desconto deve estar "
                        "entre 1 e 90."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        preco_atual = Decimal(str(jogo.preco))

        fator = (
            Decimal("100") - percentual
        ) / Decimal("100")

        novo_preco = (preco_atual * fator).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP,
        )

        if novo_preco <= Decimal("0"):
            return Response(
                {
                    "erro": (
                        "O preço final do jogo deve ser maior que zero."
                    )
                },
                status=status.HTTP_400_BAD_REQUEST,
            )

        jogo.preco = novo_preco
        jogo.save(update_fields=["preco"])

        return Response(
            {
                "id": jogo.id,
                "titulo": jogo.titulo,
                "percentual_desconto": str(percentual),
                "preco_atualizado": str(jogo.preco),
            },
            status=status.HTTP_200_OK,
        )


# CRUD de plataformas
class PlataformaViewSet(ExclusaoProtegidaMixin, ModelViewSet):
    queryset = Plataforma.objects.all()
    serializer_class = PlataformaSerializer
    pagination_class = JogoPagination

    filter_backends = [SearchFilter, OrderingFilter]

    search_fields = [
        "nome",
        "fabricante",
    ]

    ordering_fields = [
        "nome",
        "fabricante",
        "ano_lancamento",
    ]

    def get_queryset(self):
        queryset = Plataforma.objects.all()

        tipo = self.request.query_params.get("tipo")
        fabricante = self.request.query_params.get("fabricante")

        if tipo:
            queryset = queryset.filter(tipo__iexact=tipo)

        if fabricante:
            queryset = queryset.filter(
                fabricante__iexact=fabricante
            )

        return queryset


# CRUD de clientes
class ClienteViewSet(ExclusaoProtegidaMixin, ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    pagination_class = JogoPagination

    filter_backends = [SearchFilter, OrderingFilter]

    search_fields = [
        "nome",
        "email",
        "cpf",
    ]

    ordering_fields = [
        "nome",
        "email",
    ]

    def get_queryset(self):
        queryset = Cliente.objects.all()

        cpf = self.request.query_params.get("cpf")
        email = self.request.query_params.get("email")

        if cpf:
            queryset = queryset.filter(cpf=cpf)

        if email:
            queryset = queryset.filter(email__iexact=email)

        return queryset


# CRUD de pedidos
class PedidoViewSet(ModelViewSet):
    queryset = Pedido.objects.select_related(
        "cliente"
    ).prefetch_related("jogos")

    serializer_class = PedidoSerializer
    pagination_class = JogoPagination

    filter_backends = [SearchFilter, OrderingFilter]

    search_fields = [
        "cliente__nome",
        "cliente__email",
        "jogos__titulo",
    ]

    ordering_fields = [
        "data_pedido",
        "valor_total",
        "status",
    ]

    def get_queryset(self):
        queryset = Pedido.objects.select_related(
            "cliente"
        ).prefetch_related("jogos")

        cliente = self.request.query_params.get("cliente")
        jogo = self.request.query_params.get("jogo")
        status_pedido = self.request.query_params.get("status")
        forma_pagamento = self.request.query_params.get(
            "forma_pagamento"
        )

        if cliente:
            queryset = queryset.filter(
                cliente_id=validar_id(cliente, "cliente")
            )

        if jogo:
            queryset = queryset.filter(
                jogos__id=validar_id(jogo, "jogo")
            )

        if status_pedido:
            queryset = queryset.filter(
                status__iexact=status_pedido
            )

        if forma_pagamento:
            queryset = queryset.filter(
                forma_pagamento__iexact=forma_pagamento
            )

        return queryset.distinct()