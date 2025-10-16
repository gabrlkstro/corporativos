from django.shortcuts import render

def quiz(request):
    return render(request, 'quiz.html')

def resposta(request):
    nome = request.POST['nome']
    kekkei = request.POST['kekkei']
    liberacao = request.POST['liberacao']
    context = {
        'nome':nome,
        'kekkei':kekkei,
        'liberacao':liberacao,
        }
    return render(request, 'resposta.html', context)
''