import tempfile
from concurrent.futures import ThreadPoolExecutor
from unittest.mock import patch

import requests
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import connection
from django.test import (TestCase, TransactionTestCase, override_settings,
                         skipUnlessDBFeature)
from django.urls import reverse
from django.utils import timezone
from validate_docbr import CPF

from .models import Associado, ContadorAssociado


@override_settings(MEDIA_ROOT=tempfile.mkdtemp())
class AssociadoTests(TestCase):

    def setUp(self):
        # Simula o ViaCEP fora do ar: os testes não dependem da internet
        falha = patch('associados.models.requests.get', side_effect=requests.ConnectionError)
        falha.start()
        self.addCleanup(falha.stop)
        self.admin = get_user_model().objects.create_superuser('admin', password='senha-so-de-teste')

    def dados(self, **extras):
        # Dados fictícios, com CPF gerado na hora
        return {
            'nome': 'Pessoa Teste',
            'data_nascimento': '1990-05-10',
            'cpf': CPF().generate(True),
            'cep': '68455-000',
            'email': 'teste@example.com',
            'status': 'ativo',
            **extras,
        }

    def test_paginas_abrem_sem_erro(self):
        self.assertContains(self.client.get(reverse('home')), 'Bem-vindo')
        self.client.force_login(self.admin)
        for nome in ['lista_associados', 'cadastrar_associado', 'admin:index']:
            with self.subTest(pagina=nome):
                self.assertEqual(self.client.get(reverse(nome)).status_code, 200)

    def test_visitante_sem_login_nao_acessa_nada(self):
        caminhos = [
            reverse('lista_associados'),
            reverse('cadastrar_associado'),
            reverse('abrir_documento', args=['associados/laudo.pdf']),
        ]
        for caminho in caminhos:
            with self.subTest(caminho=caminho):
                resposta = self.client.get(caminho)
                self.assertRedirects(resposta, f"{reverse('admin:login')}?next={caminho}")
        self.client.post(reverse('cadastrar_associado'), self.dados())
        self.assertEqual(Associado.objects.count(), 0)

    def test_usuario_sem_permissao_e_bloqueado(self):
        self.client.force_login(get_user_model().objects.create_user('comum'))
        self.assertEqual(self.client.get(reverse('lista_associados')).status_code, 403)

    def test_tres_cadastros_recebem_numeros_em_sequencia(self):
        self.client.force_login(self.admin)
        for _ in range(3):
            resposta = self.client.post(reverse('cadastrar_associado'), self.dados())
            self.assertRedirects(resposta, reverse('lista_associados'))
        numeros = Associado.objects.order_by('id').values_list('numero_associado', flat=True)
        self.assertEqual([n[-4:] for n in numeros], ['0001', '0002', '0003'])

    def test_contador_continua_dos_associados_existentes(self):
        ano = timezone.localdate().year
        dados = self.dados(numero_associado=f'ASSOC-{ano}-0041')
        Associado.objects.create(**dados)
        novo = Associado.objects.create(**self.dados())
        self.assertEqual(novo.numero_associado, f'ASSOC-{ano}-0042')

    def test_laudo_aceita_pdf_e_recusa_html(self):
        self.client.force_login(self.admin)
        html = SimpleUploadedFile('laudo.html', b'<script></script>')
        self.client.post(reverse('cadastrar_associado'), self.dados(laudo_medico=html))
        self.assertEqual(Associado.objects.count(), 0)

        pdf = SimpleUploadedFile('laudo-maria.pdf', b'%PDF-1.4')
        self.client.post(reverse('cadastrar_associado'), self.dados(laudo_medico=pdf))
        laudo = Associado.objects.get().laudo_medico
        self.assertNotIn('maria', laudo.name)
        self.assertEqual(self.client.get(laudo.url).status_code, 200)
        self.client.logout()
        self.assertEqual(self.client.get(laudo.url).status_code, 302)


# O SQLite não trata gravações simultâneas como o PostgreSQL, então lá este teste é pulado
@skipUnlessDBFeature('has_select_for_update')
class CadastrosSimultaneosTests(TransactionTestCase):

    def test_cadastros_ao_mesmo_tempo_nao_falham_nem_repetem_numero(self):
        quantidade = 20
        cpfs = [CPF().generate(True) for _ in range(quantidade)]

        def cadastrar(cpf):
            try:
                return Associado.objects.create(
                    nome='Pessoa Teste', cpf=cpf, email='teste@example.com').numero_associado
            finally:
                connection.close()

        with patch('associados.models.requests.get', side_effect=requests.ConnectionError):
            with ThreadPoolExecutor(max_workers=quantidade) as grupo:
                numeros = list(grupo.map(cadastrar, cpfs))

        esperado = [f'{n:04d}' for n in range(1, quantidade + 1)]
        self.assertEqual(sorted(n[-4:] for n in numeros), esperado)
        self.assertEqual(ContadorAssociado.objects.get().ultimo, quantidade)
