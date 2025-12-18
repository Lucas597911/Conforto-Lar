from django.shortcuts import render, get_object_or_404, redirect
from .models import Produto
from .forms import ProdutoForm, CategoriaForm
from django.contrib.auth.decorators import permission_required

def lista_produtos(request):
    produtos = Produto.objects.all()
    return render(request, 'produtos/lista.html', {'produtos': produtos})

def detalhe_produto(request, id):
    produto = get_object_or_404(Produto, id=id)
    return render(request, 'produtos/detalhe.html', {'produto': produto})

@permission_required('produtos.add_produto', raise_exception=True)
def adicionar_produto(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lista_produtos')  # Redireciona para a lista
    else:
        form = ProdutoForm()

    return render(request, 'produtos/form.html', {'form': form})

@permission_required("produtos.change_produto", raise_exception=True)
def editar_produto(request, id):
    produto = get_object_or_404(Produto, id=id)
    form = ProdutoForm(request.POST or None, request.FILES or None, instance=produto)
    if form.is_valid():
        form.save()
        return redirect("lista_produtos")
    return render(request, "produtos/form.html", {"form": form, "titulo": "Editar Produto"})


@permission_required("produtos.delete_produto", raise_exception=True)
def excluir_produto(request, id):
    produto = get_object_or_404(Produto, id=id)
    if request.method == "POST":
        produto.delete()
        return redirect("lista_produtos")
    return render(request, "produtos/excluir.html", {"produto": produto})


@permission_required("produtos.add_produto", raise_exception=True)
def adicionar_categoria(request):
    form = CategoriaForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("lista_produtos")
    return render(request, "produtos/form.html", {"form": form, "titulo": "Adicionar Categoria"})

