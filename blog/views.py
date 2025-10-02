from django.shortcuts import render
from django.http import HttpResponse,JsonResponse

# Create your views here.
def hello(request):
    return HttpResponse("Bem-vindo ao meu blog!")

def eco(request, msg):
    return HttpResponse(f"Você digitou: {msg}")

def info(request):
    data =  {
     "disciplina": "RAD",
     "framework": "Django",
     "semestre": "2025.2"
  }

    return JsonResponse(data)

def template (request):
    numero = 1

    contexto = {
        "usuario" : "Heitor",
        "numero" : numero,
        "resultado": numero * 2,
        "is_logged_in": True,
        "idade": 18,
        "role": "admin",
    }

    lista_produtos = [
        {"nome": "livro", "preco": 50},
        {"nome": "caderno", "preco": 30},
        {"nome": "lápis", "preco": 2},
        {"nome": "borracha", "preco": 2},
    ]

    # Adiciona a lista de produtos ao dicionário de contexto
    contexto["produtos"] = lista_produtos

    return render (request, "template.html", contexto)

def home (request):
    return render (request, "home.html")

def contato (request, telefone):

    contexto = {
        "url_telefone": telefone,
    }

    return render (request, "contato.html", contexto)

def about (request):
    return render (request, "about.html")