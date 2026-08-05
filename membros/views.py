from django import forms
from django.shortcuts import render, redirect, get_object_or_404
from .models import Membros
from .forms import MembrosForm


class MembrosForm(forms.ModelForm):

    class Meta:
        model = Membros
        fields = ['nome_completo', 'email', 'telefone', 'data_cadastro', 'situacao']

        widgets = {
            'data_cadastro': forms.DateInput(attrs={'type': 'date'}),
            'telefone': forms.NumberInput(attrs={'placeholder': 'Digite apenas números'}),
        }

        labels = {
            'nome_completo': 'Nome Completo',
            'telefone': 'Telefone',
            'data_cadastro': 'Data de Cadastro',
        }

def editar_membro(request, id):
    membro = get_object_or_404(Membros, id=id)  

    if request.method == "POST":
    
        membro.nome_completo = request.POST.get("nome_completo")
        membro.save()
        return redirect("listar_membros") 

    return render(request, "editar_membro.html", {"membro": membro})

def listar_membros(request):
    lista = Membros.objects.all()
    return render(request, "membros/usuarios.html", {"membros": lista})


def criar_membro(request):
    if request.method == "POST":
        form = MembrosForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('listar_membros')
    else:
        form = MembrosForm()

    return render(request, "membros/criar.html", {'form': form})


def atualizar_membro(request, id):
    membro = Membros.objects.get(id=id)

    if request.method == "POST":
        form = MembrosForm(request.POST, instance=membro)
        if form.is_valid():
            form.save()
            return redirect('listar_membros')
    else:
        form = MembrosForm(instance=membro)

    return render(request, "membros/atualizar.html", {'form': form})


def deletar_membro(request, id):
    membro = Membros.objects.get(id=id)
    membro.delete()
    return redirect('listar_membros')