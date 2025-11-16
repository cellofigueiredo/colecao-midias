from django.shortcuts import render, get_object_or_404
from .models import LP, Livro, JogoVideoGame
from django.db.models import Q

def home(request):
    # últimos itens para os carrosséis
    lps = LP.objects.all().order_by('-id')[:10]
    livros = Livro.objects.all().order_by('-id')[:10]
    jogos = JogoVideoGame.objects.all().order_by('-id')[:10]

    # contadores
    total_lps = LP.objects.count()
    total_livros = Livro.objects.count()
    total_jogos = JogoVideoGame.objects.count()

    context = {
        'lps': lps,
        'livros': livros,
        'jogos': jogos,
        'total_lps': total_lps,
        'total_livros': total_livros,
        'total_jogos': total_jogos,
    }
    return render(request, 'colecao/home.html', context)

def lista_lps(request):
    q = request.GET.get('q', '')
    lps = LP.objects.all()
    if q:
        lps = lps.filter(
            Q(titulo__icontains=q) |
            Q(artista__icontains=q) |
            Q(genero__icontains=q)
        )
    lps = lps.order_by('artista', 'titulo')
    return render(request, 'colecao/lista_lps.html', {'lps': lps, 'q': q})

def lista_livros(request):
    q = request.GET.get('q', '')
    livros = Livro.objects.all()
    if q:
        livros = livros.filter(
            Q(titulo__icontains=q) |
            Q(autor__icontains=q) |
            Q(genero__icontains=q)
        )
    livros = livros.order_by('autor', 'titulo')
    return render(request, 'colecao/lista_livros.html', {'livros': livros, 'q': q})

def lista_jogos(request):
    q = request.GET.get('q', '')
    jogos = JogoVideoGame.objects.all()
    if q:
        jogos = jogos.filter(
            Q(titulo__icontains=q) |
            Q(plataforma__icontains=q) |
            Q(genero__icontains=q)
        )
    jogos = jogos.order_by('plataforma', 'titulo')
    return render(request, 'colecao/lista_jogos.html', {'jogos': jogos, 'q': q})


# ---------- DETALHES ----------

def detalhe_lp(request, pk):
    lp = get_object_or_404(LP, pk=pk)
    return render(request, 'colecao/detalhe_lp.html', {'lp': lp})

def detalhe_livro(request, pk):
    livro = get_object_or_404(Livro, pk=pk)
    return render(request, 'colecao/detalhe_livro.html', {'livro': livro})

def detalhe_jogo(request, pk):
    jogo = get_object_or_404(JogoVideoGame, pk=pk)
    return render(request, 'colecao/detalhe_jogo.html', {'jogo': jogo})
