"""
Vues de l'app tourisme — Agro-tourisme Ferme Kaydara
"""
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import VisiteTouristique, Reservation, InfoTouristique
from .forms import ReservationForm


def liste_visites_view(request):
    """Liste des visites touristiques disponibles."""
    visites = VisiteTouristique.objects.filter(active=True)
    infos   = InfoTouristique.objects.all()
    return render(request, 'tourisme/liste_visites.html', {
        'titre': 'Agro-Tourisme — Découvrez Kaydara',
        'visites': visites,
        'infos': infos,
    })


def detail_visite_view(request, pk):
    """Détail d'une visite touristique."""
    visite = get_object_or_404(VisiteTouristique, pk=pk, active=True)
    return render(request, 'tourisme/detail_visite.html', {
        'titre': visite.nom,
        'visite': visite,
    })


@login_required
def reserver_visite_view(request, pk):
    """Réserver une visite touristique."""
    visite = get_object_or_404(VisiteTouristique, pk=pk, active=True)

    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save(commit=False)
            reservation.visiteur      = request.user
            reservation.visite        = visite
            reservation.montant_total = visite.prix * reservation.nombre_personnes
            reservation.save()
            messages.success(request,
                f'✅ Réservation confirmée pour "{visite.nom}" le '
                f'{reservation.date_visite}. Nous vous contacterons très bientôt.')
            return redirect('tourisme:mes_reservations')
    else:
        form = ReservationForm(initial={'telephone': request.user.telephone})

    return render(request, 'tourisme/reserver_visite.html', {
        'titre': f'Réserver : {visite.nom}',
        'visite': visite,
        'form': form,
    })


@login_required
def mes_reservations_view(request):
    """Mes réservations de visites."""
    reservations = Reservation.objects.filter(
        visiteur=request.user
    ).select_related('visite')
    return render(request, 'tourisme/mes_reservations.html', {
        'titre': 'Mes Réservations',
        'reservations': reservations,
    })
