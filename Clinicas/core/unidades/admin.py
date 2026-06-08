from django.contrib import admin
from .models import Unidade

# Register your models here.

@admin.register(Unidade)
class UnidadeAdmin(admin.ModelAdmin):
    list_display = ('nome', 'bairro','cidade','ativa',)
    list_filter = ('bairro','ativa',)
    search_fields = ('nome', 'bairro','cidade','estado',)
    ordering = ('nome',)

    