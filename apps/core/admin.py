from django.contrib import admin
from .models import Actualite, Partenaire, MembreEquipe, Temoignage, StatistiqueFerme


@admin.register(Actualite)
class ActualiteAdmin(admin.ModelAdmin):
    list_display = ['titre', 'date_publication', 'publie']
    list_filter = ['publie']
    search_fields = ['titre']
    list_editable = ['publie']


@admin.register(Partenaire)
class PartenaireAdmin(admin.ModelAdmin):
    list_display = ['nom', 'site_web', 'ordre']
    list_editable = ['ordre']


@admin.register(MembreEquipe)
class MembreEquipeAdmin(admin.ModelAdmin):
    list_display = ['nom', 'poste', 'ordre']
    list_editable = ['ordre']
    search_fields = ['nom', 'poste']


@admin.register(Temoignage)
class TemoignageAdmin(admin.ModelAdmin):
    list_display = ['nom', 'village', 'annee', 'publie']
    list_filter = ['publie']
    list_editable = ['publie']


@admin.register(StatistiqueFerme)
class StatistiqueAdmin(admin.ModelAdmin):
    list_display = ['libelle', 'valeur', 'icone', 'ordre']
    list_editable = ['valeur', 'ordre']
