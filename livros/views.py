from django.shortcuts import render, get_object_or_404
from .models import Livro
from django.core.paginator import Paginator

def home(request):
    """Página inicial — exibe os 6 livros mais recentes."""
    livros = Livro.objects.filter(disponivel=True).order_by('-criado_em')[:6]
    contexto = {'livros': livros}
    return render(request, 'livros/home.html', contexto)




def lista_livros(request):
    busca = request.GET.get('q', '')
    livros = Livro.objects.filter(disponivel=True)

    if busca:
        livros = livros.filter(titulo__icontains=busca)

    paginator = Paginator(livros, 6)  # 6 livros por página
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    contexto = {
        'page_obj': page_obj,
        'busca': busca,
    }
    return render(request, 'livros/lista.html', contexto)


def detalhe_livro(request, pk):
    """Exibe os detalhes de um livro específico."""
    livro = get_object_or_404(Livro, pk=pk, disponivel=True)
    contexto = {'livro': livro}
    return render(request, 'livros/detalhe.html', contexto)