
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import JogoViewSet, resumo_jogos

router = DefaultRouter()
router.register(r"jogos", JogoViewSet, basename="jogo")

urlpatterns = [
    path("jogos/resumo/", resumo_jogos, name="jogos-resumo"),
    path("", include(router.urls)),
]
