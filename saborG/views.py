from django.shortcuts import render,redirect
from django.urls import reverse
from django.http import HttpResponse, HttpResponseRedirect
from .service import spoonacular
# Create your views here.

def index(request):
    
    return render(request,'saborG/index.html')


def login(request):
    if request.method == "POST":


        return HttpResponseRedirect(reverse('index'))

    else:
        return render(request,'saborG/login.html')


def registrarse(request):

    return render(request,'saborG/registrarse.html')




def recetas(request):
    consulta = request.GET.get('consulta', 'pasta')  # Ejemplo de consulta
    diet = request.GET.get('diet', None)
    intolerances = request.GET.getlist('intolerances', None)
    recetas = spoonacular.buscar_recetas(consulta, diet, intolerances)

    return render(request,'saborG/recetas.html',{'recetas':recetas})