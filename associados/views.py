from django.conf import settings
from django.contrib import messages  # Para exibir mensagens no template
from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import redirect, render
from django.views.static import serve

from .forms import AssociadoForm
from .models import Associado


# Exibe o formulário e processa o cadastro de associado
@login_required
@permission_required('associados.add_associado', raise_exception=True)
def cadastrar_associado(request):
    if request.method == 'POST':
        # Inclui request.FILES para lidar com uploads de arquivos
        form = AssociadoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()  # Salva o novo associado no banco de dados
            messages.success(request, 'Cadastro realizado com sucesso!')
            return redirect('lista_associados')  # Redireciona para a lista após salvar
    else:
        form = AssociadoForm()

    return render(request, 'associados/cadastrar.html', {'form': form})


# Exibe uma lista com todos os associados cadastrados
@login_required
@permission_required('associados.view_associado', raise_exception=True)
def lista_associados(request):
    associados = Associado.objects.all()
    return render(request, 'associados/lista.html', {'associados': associados})


# Entrega um documento somente a quem tem permissão para ver associados
@login_required
@permission_required('associados.view_associado', raise_exception=True)
def abrir_documento(request, caminho):
    return serve(request, caminho, document_root=settings.MEDIA_ROOT)
