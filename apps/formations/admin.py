from django.contrib import admin
from .models import Formation, Inscription, Promotion


@admin.register(Formation)
class FormationAdmin(admin.ModelAdmin):
    list_display = ['nom', 'type_formation', 'duree', 'places_disponibles', 'active']
    list_filter = ['type_formation', 'active']
    search_fields = ['nom']
    list_editable = ['active', 'places_disponibles']


@admin.register(Inscription)
class InscriptionAdmin(admin.ModelAdmin):
    list_display = ['apprenant', 'formation', 'statut', 'village', 'date_inscription']
    list_filter = ['statut', 'formation']
    search_fields = ['apprenant__username', 'apprenant__first_name', 'village']
    list_editable = ['statut']
    readonly_fields = ['date_inscription']


@admin.register(Promotion)
class PromotionAdmin(admin.ModelAdmin):
    list_display = ['annee', 'nombre_apprenants']
    ordering = ['-annee']
