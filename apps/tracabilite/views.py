"""
Vues de traçabilité produits - Ferme Kaydara
"""
from django.shortcuts import render, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.http import HttpResponse
from .models import LotProduit, Parcelle, Producteur


def fiche_tracabilite_view(request, code_unique):
    """Page publique de traçabilité d'un produit via QR code."""
    lot = get_object_or_404(LotProduit, code_unique=code_unique)
    context = {
        'titre': f'Traçabilité - {lot.nom_produit}',
        'lot': lot,
    }
    return render(request, 'tracabilite/fiche_tracabilite.html', context)


def liste_lots_view(request):
    """Liste de tous les lots traçables (publique)."""
    lots = LotProduit.objects.select_related('parcelle', 'producteur').all()
    context = {
        'titre': 'Traçabilité des Produits Kaydara',
        'lots': lots,
    }
    return render(request, 'tracabilite/liste_lots.html', context)
