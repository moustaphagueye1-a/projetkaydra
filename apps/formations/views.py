"""
Vues de l'app formations — Ferme Kaydara
"""
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Formation, Inscription, Promotion
from .forms import InscriptionForm


def liste_formations_view(request):
    """Liste de toutes les formations disponibles."""
    formations_longues = Formation.objects.filter(active=True, type_formation='longue')
    formations_courtes = Formation.objects.filter(active=True, type_formation='courte')
    return render(request, 'formations/liste_formations.html', {
        'titre': 'Nos Formations',
        'formations_longues': formations_longues,
        'formations_courtes': formations_courtes,
    })


def detail_formation_view(request, pk):
    """Détail d'une formation."""
    formation   = get_object_or_404(Formation, pk=pk, active=True)
    deja_inscrit = False
    if request.user.is_authenticated:
        deja_inscrit = Inscription.objects.filter(
            apprenant=request.user, formation=formation
        ).exists()
    return render(request, 'formations/detail_formation.html', {
        'titre': formation.nom,
        'formation': formation,
        'deja_inscrit': deja_inscrit,
    })


@login_required
def inscription_formation_view(request, pk):
    """S'inscrire à une formation."""
    formation = get_object_or_404(Formation, pk=pk, active=True)

    if Inscription.objects.filter(apprenant=request.user, formation=formation).exists():
        messages.warning(request, 'Vous êtes déjà inscrit(e) à cette formation.')
        return redirect('formations:detail_formation', pk=pk)

    if formation.places_restantes() == 0:
        messages.error(request, 'Désolé, cette formation est complète.')
        return redirect('formations:detail_formation', pk=pk)

    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            inscription = form.save(commit=False)
            inscription.apprenant = request.user
            inscription.formation = formation
            inscription.save()
            messages.success(request,
                f'✅ Demande d\'inscription à "{formation.nom}" enregistrée ! '
                f'Notre équipe vous contactera bientôt.')
            return redirect('formations:mes_inscriptions')
    else:
        form = InscriptionForm(initial={'village': request.user.adresse})

    return render(request, 'formations/inscription_formation.html', {
        'titre': f"S'inscrire : {formation.nom}",
        'formation': formation,
        'form': form,
    })


@login_required
def mes_inscriptions_view(request):
    """Mes inscriptions aux formations."""
    inscriptions = Inscription.objects.filter(
        apprenant=request.user
    ).select_related('formation')
    return render(request, 'formations/mes_inscriptions.html', {
        'titre': 'Mes Inscriptions aux Formations',
        'inscriptions': inscriptions,
    })


def promotions_view(request):
    """Galerie des promotions historiques."""
    promotions = Promotion.objects.all()
    return render(request, 'formations/promotions.html', {
        'titre': 'Nos Promotions',
        'promotions': promotions,
    })
