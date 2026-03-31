"""
Vues de l'app core — Site vitrine Ferme Kaydara
"""
from django.shortcuts import render
from .models import Actualite, Partenaire, MembreEquipe, Temoignage, StatistiqueFerme


def accueil_view(request):
    """Page d'accueil principale."""
    from boutique.models import Produit
    from formations.models import Formation

    actualites        = Actualite.objects.filter(publie=True)[:3]
    produits_vedette  = Produit.objects.filter(disponible=True)[:4]
    formations        = Formation.objects.filter(active=True)[:3]
    temoignages       = Temoignage.objects.filter(publie=True)[:4]
    statistiques      = StatistiqueFerme.objects.all()
    partenaires       = Partenaire.objects.all()

    return render(request, 'core/accueil.html', {
        'titre': 'Ferme École Agro-écologique de Kaydara',
        'actualites': actualites,
        'produits_vedette': produits_vedette,
        'formations': formations,
        'temoignages': temoignages,
        'statistiques': statistiques,
        'partenaires': partenaires,
    })


def a_propos_view(request):
    """Page À propos — histoire, équipe, partenaires."""
    equipe      = MembreEquipe.objects.all()
    partenaires = Partenaire.objects.all()
    return render(request, 'core/a_propos.html', {
        'titre': 'À Propos — Ferme Kaydara',
        'equipe': equipe,
        'partenaires': partenaires,
    })


def activites_view(request):
    """Page des activités de la ferme."""
    return render(request, 'core/activites.html', {
        'titre': 'Nos Activités — Ferme Kaydara',
    })


def contact_view(request):
    """Page de contact."""
    return render(request, 'core/contact.html', {
        'titre': 'Contact — Ferme Kaydara',
    })


def impact_view(request):
    """Page d'impact environnemental et social."""
    statistiques = StatistiqueFerme.objects.all()
    temoignages  = Temoignage.objects.filter(publie=True)
    return render(request, 'core/impact.html', {
        'titre': 'Notre Impact — Ferme Kaydara',
        'statistiques': statistiques,
        'temoignages': temoignages,
    })
