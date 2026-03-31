"""
Vues de l'app users — Authentification et tableau de bord
"""
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import InscriptionForm, ConnexionForm, ProfilForm


def inscription_view(request):
    """Inscription d'un nouvel utilisateur."""
    if request.user.is_authenticated:
        return redirect('core:accueil')
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Bienvenue {user.first_name or user.username} ! Votre compte a été créé.')
            return redirect('core:accueil')
    else:
        form = InscriptionForm()
    return render(request, 'users/inscription.html', {'form': form, 'titre': 'Inscription'})


def connexion_view(request):
    """Connexion d'un utilisateur."""
    if request.user.is_authenticated:
        return redirect('core:accueil')
    if request.method == 'POST':
        form = ConnexionForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Bienvenue {user.first_name or user.username} !')
            next_url = request.GET.get('next', '/')
            return redirect(next_url)
        else:
            messages.error(request, 'Identifiants incorrects. Veuillez réessayer.')
    else:
        form = ConnexionForm()
    return render(request, 'users/connexion.html', {'form': form, 'titre': 'Connexion'})


@login_required
def deconnexion_view(request):
    """Déconnexion de l'utilisateur."""
    logout(request)
    messages.info(request, 'Vous avez été déconnecté. À bientôt !')
    return redirect('core:accueil')


@login_required
def dashboard_view(request):
    """Tableau de bord personnel de l'utilisateur."""
    # Imports locaux pour éviter les imports circulaires au démarrage
    from boutique.models import Commande
    from formations.models import Inscription
    from tourisme.models import Reservation

    user = request.user
    commandes    = Commande.objects.filter(client=user).order_by('-created_at')[:5]
    inscriptions = Inscription.objects.filter(apprenant=user).order_by('-date_inscription')[:3]
    reservations = Reservation.objects.filter(visiteur=user).order_by('-date_visite')[:3]

    context = {
        'titre': 'Mon Tableau de Bord',
        'commandes': commandes,
        'inscriptions': inscriptions,
        'reservations': reservations,
    }
    return render(request, 'users/dashboard.html', context)


@login_required
def profil_view(request):
    """Gestion du profil utilisateur."""
    if request.method == 'POST':
        form = ProfilForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Votre profil a été mis à jour avec succès.')
            return redirect('users:dashboard')
    else:
        form = ProfilForm(instance=request.user)
    return render(request, 'users/profil.html', {'form': form, 'titre': 'Mon Profil'})
