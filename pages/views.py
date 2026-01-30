from django.shortcuts import render

def home(request):
    contexto = {
        "mensagem": "Servidor ligado e respondendo. Parabéns, você colocou um back-end no ar."
    }
    return render(request, "pages/home.html", contexto)
