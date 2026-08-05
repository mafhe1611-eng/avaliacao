from django.urls import path 
from . import views 

urlpatterns = [
    path("", views.lista_membros, name="lista_membros"),
    path("adicionar", views.adicionar_membro, name="adicionar_membro"),
    path("editar/<int:id>", views.editar_membros, name="editar_membro"),
    path("deletar/<int:id>", views.deletar_membro, name="deletar_membro"),
] 