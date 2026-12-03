from django.db.models import Avg, Sum
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from .models import Jogo
from .serializers import JogoSerializer


class JogoViewSet(ModelViewSet):
    queryset = Jogo.objects.all()
    serializer_class = JogoSerializer

    def get_queryset(self):
        queryset = Jogo.objects.all()
        plataforma = self.request.query_params.get("plataforma")
        genero = self.request.query_params.get("genero")

        if plataforma:
            queryset = queryset.filter(plataforma__iexact=plataforma)
        if genero:
            queryset = queryset.filter(genero__iexact=genero)

        return queryset

    @action(detail=False, methods=["get"], url_path="resumo")
    def resumo(self, request):
        queryset = self.get_queryset()
        total_jogos = queryset.count()
        dados = queryset.aggregate(
            preco_medio=Avg("preco"),
            estoque_total=Sum("estoque"),
        )
        return Response(
            {
                "total_jogos": total_jogos,
                "preco_medio": round(dados["preco_medio"] or 0, 2),
                "estoque_total": dados["estoque_total"] or 0,
            }
        )
