from . import views
from django.urls import path
from django.conf.urls.static import static
from django.conf import settings

urlpatterns =[
    path('',views.index , name='index'),
    path('principal',views.index_logiado,name='principal'),
    path('recetas/<int:i>',views.recetas,name='recetas'),
    path('login',views.login,name='login'),
    path('registrarse',views.registrarse,name='registrarse'),
    path('logout',views.logout_view,name='logout'),
    path ('mi_lista',views.mi_lista,name='mi_lista'),
    path('confirmar_codigo',views.confirmar_codigo,name='confirmar_codigo'),
    path('recuperar_contra',views.recuperar_contra,name='recuperar_contra'),
    path('recuperar_cuenta/<str:val>',views.recuperar_cuenta,name='recuperar_cuenta'),
    path('Buscar_recetas',views.Buscar_recetas,name='Buscar_recetas'),
    path('perfil',views.perfil,name='perfil'),
    path('codigo',views.codigo,name='codigo'),
    path("toggle_follow_recipe/<int:id_receta>", views.toggle_follow_recipe, name="toggle_follow_recipe"),
    path('agregar-comentario/', views.agregar_comentario, name='agregar_comentario'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
