from django.contrib import admin
from . models import Membros

class MembrosAdmin(admin.ModelAdmin):
    list_display = ('nome_completo', 'email', 'telefone', 'data_cadastro', 'situacao')
    
admin.site.register(Membros, MembrosAdmin)
