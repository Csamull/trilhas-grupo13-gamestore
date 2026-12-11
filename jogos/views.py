
from decimal import Decimal, ROUND_HALF_UP

from django.db.models import Avg, Sum
from rest_framework import status
from rest_framework.decorators import action, api_view
from rest_framework.filters import OrderingFilter, SearchFilter
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from .models import Jogo
from .serializers import DescontoSerializer, JogoSerializer


# Paginacao dos resultados
class JogoPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100


# Filtros por plataforma e genero
def filtrar_jogos(request):
    queryset = Jogo.objects.select_related("plataforma").all()

    plataforma = request.query_params.get("plataforma")
    genero = request.query_params.get("genero")

    if plataforma:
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


# CRUD principal
class JogoViewSet(ModelViewSet):
    queryset = Jogo.objects.select_related("plataforma").all()
    serializer_class = JogoSerializer
    pagination_class = JogoPagination

    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ["titulo"]
    ordering_fields = ["preco", "titulo", "lancamento"]

    def get_queryset(self):
        return filtrar_jogos(self.request)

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
                        "O percentual de desconto deve estar entre 1 e 90."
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
                    "erro": "O preço final do jogo deve ser maior que zero."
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
