from . import views
from django.urls import path

urlpatterns =[
    path('',views.index , name='index'),
    path('recetas',views.recetas,name='recetas'),
    path('login',views.login,name='login'),
    path('registrarse',views.registrarse,name='registrarse'),
    path('prueba',views.prueba,name='prueba'),
]
