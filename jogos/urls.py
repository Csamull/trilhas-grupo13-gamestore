from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    ClienteViewSet,
    JogoViewSet,
    PedidoViewSet,
    PlataformaViewSet,
    resumo_jogos,
)

router = DefaultRouter()

router.register(r"jogos", JogoViewSet, basename="jogo")
router.register(r"plataformas", PlataformaViewSet, basename="plataforma")
router.register(r"clientes", ClienteViewSet, basename="cliente")
router.register(r"pedidos", PedidoViewSet, basename="pedido")

urlpatterns = [
    path("jogos/resumo/", resumo_jogos, name="jogos-resumo"),
    path("", include(router.urls)),
]