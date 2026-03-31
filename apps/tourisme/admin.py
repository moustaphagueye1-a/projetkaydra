from django.contrib import admin
from .models import VisiteTouristique, Reservation, InfoTouristique, DisponibiliteCalendrier


@admin.register(VisiteTouristique)
class VisiteAdmin(admin.ModelAdmin):
    list_display = ['nom', 'duree', 'prix', 'capacite_max', 'active']
    list_editable = ['active', 'prix']


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ['visiteur', 'visite', 'date_visite', 'nombre_personnes', 'statut', 'montant_total']
    list_filter = ['statut', 'visite']
    list_editable = ['statut']


@admin.register(InfoTouristique)
class InfoTouristiqueAdmin(admin.ModelAdmin):
    list_display = ['titre', 'icone', 'ordre']
    list_editable = ['ordre']


@admin.register(DisponibiliteCalendrier)
class DisponibiliteAdmin(admin.ModelAdmin):
    list_display = ['visite', 'date', 'places_restantes', 'disponible']
    list_filter = ['visite', 'disponible']
