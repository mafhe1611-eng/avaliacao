from django import forms

from .models import Membros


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