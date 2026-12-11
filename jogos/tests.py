
from datetime import date
from decimal import Decimal

from django.urls import resolve
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Jogo, Plataforma


class JogoAPITestCase(APITestCase):

    def setUp(self):
        self.url = "/api/jogos/"

        # Criacao das plataformas
        self.plataforma_ps5 = Plataforma.objects.create(
            nome="PS5",
            fabricante="Sony",
            tipo=Plataforma.Tipo.CONSOLE,
            ano_lancamento=2020,
        )

        self.plataforma_pc = Plataforma.objects.create(
            nome="PC",
            fabricante="Diversos",
            tipo=Plataforma.Tipo.PC,
            ano_lancamento=1981,
        )

        # Dados para cadastro de jogo
        self.dados = {
            "titulo": "God of War",
            "plataforma": self.plataforma_ps5.pk,
            "genero": "acao",
            "preco": "200.00",
            "estoque": 20,
            "lancamento": "2022-11-09",
        }

        # Criacao dos jogos
        self.jogo = Jogo.objects.create(
            titulo="God of War",
            plataforma=self.plataforma_ps5,
            genero="acao",
            preco=Decimal("200.00"),
            estoque=20,
            lancamento=date(2022, 11, 9),
        )

        self.outro_jogo = Jogo.objects.create(
            titulo="Minecraft",
            plataforma=self.plataforma_pc,
            genero="aventura",
            preco=Decimal("100.00"),
            estoque=30,
            lancamento=date(2011, 11, 18),
        )

        self.detalhe = f"{self.url}{self.jogo.id}/"
        self.desconto = self.detalhe + "aplicar_desconto/"

    # TESTES DO CRUD

    def test_listar_jogos(self):
        resposta = self.client.get(self.url)
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["count"], 2)

    def test_cadastrar_jogo(self):
        resposta = self.client.post(
            self.url, self.dados, format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Jogo.objects.count(), 3)

    def test_consultar_jogo(self):
        resposta = self.client.get(self.detalhe)
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["titulo"], "God of War")

    def test_atualizacao_completa(self):
        dados = {**self.dados, "estoque": 40}
        resposta = self.client.put(
            self.detalhe, dados, format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)

        self.jogo.refresh_from_db()
        self.assertEqual(self.jogo.estoque, 40)

    def test_atualizacao_parcial(self):
        resposta = self.client.patch(
            self.detalhe, {"estoque": 50}, format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)

        self.jogo.refresh_from_db()
        self.assertEqual(self.jogo.estoque, 50)

    def test_excluir_jogo(self):
        resposta = self.client.delete(self.detalhe)
        self.assertEqual(resposta.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(
            Jogo.objects.filter(pk=self.jogo.pk).exists()
        )

    # TESTES DE VALIDACAO

    def test_preco_zero(self):
        resposta = self.client.post(
            self.url, {**self.dados, "preco": "0"}, format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("preco", resposta.data)

    def test_preco_negativo(self):
        resposta = self.client.post(
            self.url, {**self.dados, "preco": "-10"}, format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("preco", resposta.data)

    def test_lancamento_invalido(self):
        resposta = self.client.post(
            self.url,
            {**self.dados, "lancamento": "1969-12-31"},
            format="json",
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("lancamento", resposta.data)

    def test_lancamento_limite(self):
        resposta = self.client.post(
            self.url,
            {**self.dados, "lancamento": "1970-01-01"},
            format="json",
        )
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)

    def test_plataforma_invalida(self):
        resposta = self.client.post(
            self.url,
            {**self.dados, "plataforma": "mobile"},
            format="json",
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_estoque_negativo(self):
        resposta = self.client.post(
            self.url,
            {**self.dados, "estoque": -1},
            format="json",
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_campos_obrigatorios(self):
        resposta = self.client.post(
            self.url, {}, format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_id_somente_leitura(self):
        resposta = self.client.post(
            self.url,
            {**self.dados, "id": 99999},
            format="json",
        )
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
        self.assertNotEqual(resposta.data["id"], 99999)

    # TESTES DE ERROS HTTP

    def test_jogo_inexistente(self):
        resposta = self.client.get(self.url + "999999/")
        self.assertEqual(resposta.status_code, status.HTTP_404_NOT_FOUND)

    def test_metodo_nao_permitido(self):
        resposta = self.client.put(
            self.url, self.dados, format="json"
        )
        self.assertEqual(
            resposta.status_code,
            status.HTTP_405_METHOD_NOT_ALLOWED,
        )

    # TESTES DE FILTROS

    def test_filtro_plataforma(self):
        resposta = self.client.get(
            self.url,
            {"plataforma": "PS5"},
        )

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["count"], 1)
        self.assertEqual(
            resposta.data["results"][0]["plataforma"],
            self.plataforma_ps5.pk,
        )

    def test_filtro_genero(self):
        resposta = self.client.get(
            self.url, {"genero": "aventura"}
        )
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["count"], 1)
        self.assertEqual(
            resposta.data["results"][0]["titulo"], "Minecraft"
        )

    def test_filtros_combinados(self):
        resposta = self.client.get(
            self.url,
            {"plataforma": "PS5", "genero": "acao"},
        )
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["count"], 1)

    # TESTES DE DESCONTO

    def test_desconto_valido(self):
        resposta = self.client.post(
            self.desconto, {"percentual": 20}, format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)

        self.jogo.refresh_from_db()
        self.assertEqual(self.jogo.preco, Decimal("160.00"))

    def test_desconto_minimo(self):
        resposta = self.client.post(
            self.desconto, {"percentual": 1}, format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)

        self.jogo.refresh_from_db()
        self.assertEqual(self.jogo.preco, Decimal("198.00"))

    def test_desconto_maximo(self):
        resposta = self.client.post(
            self.desconto, {"percentual": 90}, format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)

        self.jogo.refresh_from_db()
        self.assertEqual(self.jogo.preco, Decimal("20.00"))

    def test_descontos_invalidos(self):
        for percentual in [0, 91, -10, "abc", 1.5]:
            with self.subTest(percentual=percentual):
                resposta = self.client.post(
                    self.desconto,
                    {"percentual": percentual},
                    format="json",
                )

                self.assertEqual(
                    resposta.status_code,
                    status.HTTP_400_BAD_REQUEST,
                )

                self.jogo.refresh_from_db()
                self.assertEqual(
                    self.jogo.preco, Decimal("200.00")
                )

    def test_percentual_ausente(self):
        resposta = self.client.post(
            self.desconto, {}, format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_desconto_nao_pode_zerar_preco(self):
        self.jogo.preco = Decimal("0.01")
        self.jogo.save()

        resposta = self.client.post(
            self.desconto, {"percentual": 90}, format="json"
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)

        self.jogo.refresh_from_db()
        self.assertEqual(self.jogo.preco, Decimal("0.01"))

    # TESTES DA ROTA AUXILIAR

    def test_resumo(self):
        resposta = self.client.get(self.url + "resumo/")

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["total_jogos"], 2)
        self.assertEqual(resposta.data["estoque_total"], 50)
        self.assertEqual(
            resposta.data["preco_medio"], Decimal("150.00")
        )

    def test_resumo_independente(self):
        rota = resolve(self.url + "resumo/")
        self.assertFalse(hasattr(rota.func, "actions"))

    def test_resumo_rejeita_post(self):
        resposta = self.client.post(
            self.url + "resumo/", {}, format="json"
        )
        self.assertEqual(
            resposta.status_code,
            status.HTTP_405_METHOD_NOT_ALLOWED,
        )

    # TESTES DAS FUNCIONALIDADES EXTRAS

    def test_busca_por_titulo(self):
        resposta = self.client.get(
            self.url, {"search": "Minecraft"}
        )
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["count"], 1)

    def test_ordenacao_crescente(self):
        resposta = self.client.get(
            self.url, {"ordering": "preco"}
        )
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)

        resultados = resposta.data["results"]
        precos = [Decimal(jogo["preco"]) for jogo in resultados]

        self.assertEqual(precos, sorted(precos))

    def test_ordenacao_decrescente(self):
        resposta = self.client.get(
            self.url, {"ordering": "-preco"}
        )
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)

        resultados = resposta.data["results"]
        precos = [Decimal(jogo["preco"]) for jogo in resultados]

        self.assertEqual(precos, sorted(precos, reverse=True))

    def test_paginacao(self):
        resposta = self.client.get(
            self.url, {"page_size": 1}
        )
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["count"], 2)
        self.assertEqual(len(resposta.data["results"]), 1)
        self.assertIsNotNone(resposta.data["next"])

    def test_segunda_pagina(self):
        resposta = self.client.get(
            self.url, {"page_size": 1, "page": 2}
        )
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resposta.data["results"]), 1)
        self.assertIsNotNone(resposta.data["previous"])
