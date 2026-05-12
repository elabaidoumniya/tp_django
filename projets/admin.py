from django.contrib import admin
from .models import Projet, Tache


@admin.register(Projet)
class ProjetAdmin(admin.ModelAdmin):
    list_display  = ('nom', 'statut', 'date_debut', 'date_fin', 'created_at')
    list_filter   = ('statut',)
    search_fields = ('nom', 'description')


@admin.register(Tache)
class TacheAdmin(admin.ModelAdmin):
    list_display  = ('titre', 'projet', 'statut', 'priorite', 'date_fin')
    list_filter   = ('statut', 'priorite')
    search_fields = ('titre',)