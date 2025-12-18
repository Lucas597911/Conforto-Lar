from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import Group
from .forms import CadastroClienteForm


def cadastro_cliente(request):
    if request.method == 'POST':
        form = CadastroClienteForm(request.POST)
        if form.is_valid():
            user = form.save()

            # adiciona ao grupo Clientes
            grupo_clientes, _ = Group.objects.get_or_create(name='Clientes')
            user.groups.add(grupo_clientes)

            login(request, user)
            return redirect('home')
    else:
        form = CadastroClienteForm()

    return render(request, 'usuarios/cadastro.html', {'form': form})


# função para validar funcionário
def is_funcionario(user):
    return user.groups.filter(name='Funcionarios').exists()


@login_required
@user_passes_test(is_funcionario)
def area_funcionario(request):
    return render(request, 'usuarios/area_funcionario.html')
