from pathlib import Path
from uuid import uuid4

import requests
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models, transaction
from django.utils import timezone
from validate_docbr import CPF

STATUS_CHOICES = [
    ('ativo', 'Ativo'),
    ('inativo', 'Inativo'),
    ('suspenso', 'Suspenso'),
]


# Upload dinâmico por associado
def upload_path(instance, filename):
    numero = instance.numero_associado or 'novo'
    extensao = Path(filename).suffix.lower()
    return f'associados/{numero}/{uuid4().hex}{extensao}'  # Nome aleatório, sem dados pessoais


# Regras para os documentos enviados
TAMANHO_MAXIMO_MB = 5


def validar_tamanho(arquivo):
    if arquivo.size > TAMANHO_MAXIMO_MB * 1024 * 1024:
        raise ValidationError(f"O arquivo deve ter no máximo {TAMANHO_MAXIMO_MB} MB.")


VALIDADORES_DOCUMENTO = [FileExtensionValidator(['pdf', 'jpg', 'jpeg', 'png']), validar_tamanho]


# Validador de CPF com segurança reforçada
def validar_cpf(value):
    if not value:
        return  # Ignora se estiver em branco

    cpf = CPF()
    cpf_num = value.replace('.', '').replace('-', '')

    if cpf_num == cpf_num[0] * len(cpf_num):
        raise ValidationError("CPF inválido: todos os dígitos são iguais.")

    if not cpf.validate(value):
        raise ValidationError("CPF inválido.")


# Guarda o último número usado em cada ano.
# Sem ele, dois cadastros no mesmo instante poderiam receber o mesmo número.
class ContadorAssociado(models.Model):
    ano = models.PositiveIntegerField(unique=True)
    ultimo = models.PositiveIntegerField(default=0)

    @classmethod
    def proximo(cls, ano):
        """Reserva o próximo número. Deve ser chamado dentro de transaction.atomic()."""
        if not cls.objects.filter(ano=ano).exists():
            # Primeiro uso no ano: continua a partir dos associados que já existem
            numeros = Associado.objects.filter(
                numero_associado__startswith=f"ASSOC-{ano}-").values_list('numero_associado', flat=True)
            ultimo = max((int(numero.split('-')[2]) for numero in numeros), default=0)
            cls.objects.get_or_create(ano=ano, defaults={'ultimo': ultimo})

        # O UPDATE trava a linha: o segundo cadastro espera o primeiro terminar
        cls.objects.filter(ano=ano).update(ultimo=models.F('ultimo') + 1)
        return cls.objects.get(ano=ano).ultimo


# Modelo que representa um associado no sistema
class Associado(models.Model):
    numero_associado = models.CharField(max_length=20, unique=True, blank=True, db_index=True)

    # DADOS PESSOAIS
    nome = models.CharField(max_length=100)
    nome_social = models.CharField(max_length=100, blank=True)  # Para respeitar identidade de gênero
    data_nascimento = models.DateField(default='1900-01-01')
    cpf = models.CharField(max_length=14, unique=True, db_index=True,
                           validators=[validar_cpf]) # CPF do associado – precisa ser único
    rg = models.CharField(max_length=20, blank=True)
    orgao_emissor = models.CharField(max_length=20, blank=True)
    sexo = models.CharField(max_length=20, blank=True)
    estado_civil = models.CharField(max_length=20, blank=True)
    nacionalidade = models.CharField(max_length=50, blank=True)
    naturalidade = models.CharField(max_length=50, blank=True)

    # CONTATO E ENDEREÇO (Agora com campos separados)
    cep = models.CharField(max_length=10, default='00000-000')  # O CEP continua armazenado
    logradouro = models.CharField(max_length=100, blank=True)  # Rua, avenida, etc.
    complemento = models.CharField(max_length=100, blank=True)  # Complemento do endereço (se houver)
    bairro = models.CharField(max_length=100, blank=True)  # Bairro
    cidade = models.CharField(max_length=100, blank=True)  # Cidade
    uf = models.CharField(max_length=2, blank=True)  # Estado (UF)
    telefone = models.CharField(max_length=15, blank=True)  # Telefone
    email = models.EmailField()  # Email

    # INFORMAÇÕES SOBRE A DEFICIÊNCIA
    tipo_deficiencia = models.CharField(max_length=100, default="Não informado", blank=True)
    cid = models.CharField(max_length=20, blank=True)  # Classificação Internacional de Doenças
    laudo_medico = models.FileField(upload_to=upload_path, blank=True, validators=VALIDADORES_DOCUMENTO)
    necessidades_acessibilidade = models.TextField(blank=True)
    data_diagnostico = models.DateField(blank=True, null=True)

    # DOCUMENTAÇÃO LEGAL
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ativo')  # Ativo, Inativo etc.
    comprovante_residencia = models.FileField(upload_to=upload_path, blank=True, validators=VALIDADORES_DOCUMENTO)
    autorizacao_uso_imagem = models.BooleanField(default=False)
    termo_adesao = models.FileField(upload_to=upload_path, blank=True, validators=VALIDADORES_DOCUMENTO)

    # RESPONSÁVEL LEGAL (CASO O ASSOCIADO NÃO SEJA MAIOR DE IDADE OU TENHA INTERDIÇÃO)
    responsavel_nome = models.CharField(max_length=100, blank=True)
    responsavel_parentesco = models.CharField(max_length=50, blank=True)
    responsavel_rg = models.CharField(max_length=20, blank=True)
    responsavel_cpf = models.CharField(max_length=14, blank=True, validators=[validar_cpf])
    responsavel_documento = models.FileField(upload_to=upload_path, blank=True, validators=VALIDADORES_DOCUMENTO)

    # INFORMAÇÕES SOCIOECONÔMICAS
    escolaridade = models.CharField(max_length=100, blank=True)
    ocupacao = models.CharField(max_length=100, blank=True)
    renda_familiar = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    recebe_beneficio = models.CharField(max_length=100, blank=True)
    participa_outros_programas = models.TextField(blank=True)

    # Se o associado está ativo ou não
    ativo = models.BooleanField(default=True)

    # Data de entrada é definida automaticamente na criação
    data_entrada = models.DateField(auto_now_add=True)

    # Função para preencher o endereço automaticamente com base no CEP
    def preencher_endereco_via_cep(self):
        """Preenche automaticamente os campos de endereço usando a API ViaCEP"""
        if not self.cep:
            return  # Se o CEP estiver vazio, não faz nada

        # Limpeza do formato do CEP (remove pontos e traços)
        cep_limpo = self.cep.replace("-", "").strip()

        # Se o ViaCEP estiver fora do ar, o cadastro continua sem o preenchimento automático
        try:
            response = requests.get(f"https://viacep.com.br/ws/{cep_limpo}/json/", timeout=5)
            response.raise_for_status()
            dados = response.json()
        except requests.RequestException:
            return

        if dados.get("erro"):
            return

        # Preenche só o que está vazio, para não apagar o que a pessoa digitou
        self.logradouro = self.logradouro or dados.get("logradouro", "")
        self.bairro = self.bairro or dados.get("bairro", "")
        self.cidade = self.cidade or dados.get("localidade", "")
        self.uf = self.uf or dados.get("uf", "")

    # Sobrescrevendo o método save para preencher automaticamente o número do associado
    def save(self, *args, **kwargs):
        """Preenche o endereço pelo CEP e gera o número do associado"""
        # A consulta à internet vem antes, para não segurar a fila de cadastros
        self.preencher_endereco_via_cep()

        if self.numero_associado:
            super().save(*args, **kwargs)
            return

        # Número e cadastro são gravados juntos: se um falhar, nenhum dos dois fica
        with transaction.atomic():
            ano_atual = timezone.localdate().year
            self.numero_associado = f"ASSOC-{ano_atual}-{ContadorAssociado.proximo(ano_atual):04d}"
            try:
                super().save(*args, **kwargs)
            except Exception:
                self.numero_associado = ''
                raise

    # Representação do associado (exibido no admin e em listas)
    def __str__(self):
        return f"{self.nome} ({self.numero_associado or 'sem número'})"
