from django.shortcuts import render, redirect, get_object_or_404
from .models import Produto

def home(request):
    produtos = Produto.objects.all()
    return render(request, 'home.html', {'produtos': produtos})

def cadastrar(request):
    if request.method == "POST":
        nome = request.POST.get("nome")
        quantidade = request.POST.get("quantidade")
        preco = request.POST.get("preco")

        try:
            Produto.objects.create(
                nome=nome,
                quantidade=int(quantidade),
                preco=float(preco)
            )
            return redirect('home')
        except (ValueError, TypeError):
            return render(request, 'cadastrar.html', {'erro': 'Quantidade e Preço devem ser números válidos'})

    return render(request, 'cadastrar.html')


def editar(request, id):
    produto = get_object_or_404(Produto, id=id)

    if request.method == "POST":
        try:
            produto.nome = request.POST.get("nome")
            produto.quantidade = int(request.POST.get("quantidade"))
            produto.preco = float(request.POST.get("preco"))
            produto.save()
            return redirect('home')
        except (ValueError, TypeError):
            return render(request, 'editar.html', {'produto': produto, 'erro': 'Quantidade e Preço devem ser números válidos'})

    return render(request, 'editar.html', {'produto': produto})


def excluir(request, id):
    produto = get_object_or_404(Produto, id=id)
    produto.delete()
    return redirect('home')


def lancar_venda(request, id):
    produto = get_object_or_404(Produto, id=id)
    
    if request.method == "POST":
        quantidade_venda = request.POST.get("quantidade_venda")
        
        try:
            quantidade_venda = int(quantidade_venda)
            if quantidade_venda <= 0:
                return redirect('home')
            
            if quantidade_venda > produto.quantidade:
                return redirect('home')
            
            produto.quantidade -= quantidade_venda
            produto.save()
            return redirect('home')
        except (ValueError, TypeError):
            return redirect('home')
    
    return redirect('home')
