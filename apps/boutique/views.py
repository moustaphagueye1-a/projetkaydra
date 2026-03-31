"""
Vues e-commerce de la boutique Kaydara
"""
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Produit, Categorie, Panier, ArticlePanier, Commande, ArticleCommande
from .forms import CommandeForm


def get_or_create_panier(request):
    """Récupère ou crée le panier pour l'utilisateur ou la session."""
    if request.user.is_authenticated:
        panier, _ = Panier.objects.get_or_create(
            client=request.user,
            defaults={'session_key': None}
        )
    else:
        if not request.session.session_key:
            request.session.create()
        session_key = request.session.session_key
        panier, _ = Panier.objects.get_or_create(
            session_key=session_key,
            client=None
        )
    return panier


def catalogue_view(request):
    """Catalogue de tous les produits disponibles."""
    categories = Categorie.objects.all()
    cat_id     = request.GET.get('categorie')
    recherche  = request.GET.get('q', '')

    produits = Produit.objects.filter(disponible=True)
    if cat_id:
        produits = produits.filter(categorie_id=cat_id)
    if recherche:
        produits = produits.filter(nom__icontains=recherche)

    return render(request, 'boutique/catalogue.html', {
        'titre': 'Boutique — Produits Kaydara',
        'produits': produits,
        'categories': categories,
        'categorie_active': cat_id,
        'recherche': recherche,
    })


def detail_produit_view(request, pk):
    """Fiche détaillée d'un produit."""
    produit = get_object_or_404(Produit, pk=pk, disponible=True)
    produits_similaires = Produit.objects.filter(
        categorie=produit.categorie, disponible=True
    ).exclude(pk=pk)[:4]
    return render(request, 'boutique/detail_produit.html', {
        'titre': produit.nom,
        'produit': produit,
        'produits_similaires': produits_similaires,
    })


def ajouter_panier_view(request, pk):
    """Ajoute un produit au panier."""
    produit  = get_object_or_404(Produit, pk=pk, disponible=True)
    panier   = get_or_create_panier(request)
    quantite = int(request.POST.get('quantite', 1))

    article, created = ArticlePanier.objects.get_or_create(
        panier=panier, produit=produit,
        defaults={'quantite': quantite}
    )
    if not created:
        article.quantite += quantite
        article.save()

    messages.success(request, f'"{produit.nom}" ajouté au panier !')
    return redirect('boutique:panier')


def panier_view(request):
    """Affiche le contenu du panier."""
    panier = get_or_create_panier(request)
    return render(request, 'boutique/panier.html', {
        'titre': 'Mon Panier',
        'panier': panier,
    })


def supprimer_article_view(request, article_id):
    """Supprime un article du panier."""
    panier  = get_or_create_panier(request)
    article = get_object_or_404(ArticlePanier, pk=article_id, panier=panier)
    nom = article.produit.nom
    article.delete()
    messages.info(request, f'"{nom}" retiré du panier.')
    return redirect('boutique:panier')


def modifier_quantite_view(request, article_id):
    """Modifie la quantité d'un article du panier."""
    panier   = get_or_create_panier(request)
    article  = get_object_or_404(ArticlePanier, pk=article_id, panier=panier)
    quantite = int(request.POST.get('quantite', 1))
    if quantite < 1:
        article.delete()
    else:
        article.quantite = quantite
        article.save()
    return redirect('boutique:panier')


@login_required
def checkout_view(request):
    """Finalisation et validation de la commande."""
    panier = get_or_create_panier(request)
    if not panier.articles.exists():
        messages.warning(request, 'Votre panier est vide.')
        return redirect('boutique:catalogue')

    if request.method == 'POST':
        form = CommandeForm(request.POST)
        if form.is_valid():
            commande = form.save(commit=False)
            commande.client        = request.user
            commande.montant_total = panier.total()
            commande.save()

            for item in panier.articles.all():
                ArticleCommande.objects.create(
                    commande      = commande,
                    produit       = item.produit,
                    nom_produit   = item.produit.nom,
                    prix_unitaire = item.produit.prix,
                    quantite      = item.quantite,
                )
                # Déduire du stock
                item.produit.stock = max(0, item.produit.stock - item.quantite)
                item.produit.save()

            panier.articles.all().delete()
            return redirect('boutique:confirmation_commande', pk=commande.pk)
    else:
        form = CommandeForm(initial={
            'adresse_livraison': request.user.adresse,
            'telephone':         request.user.telephone,
        })

    return render(request, 'boutique/checkout.html', {
        'titre': 'Finaliser ma Commande',
        'panier': panier,
        'form': form,
    })


@login_required
def confirmation_commande_view(request, pk):
    """Page de confirmation après commande."""
    commande = get_object_or_404(Commande, pk=pk, client=request.user)
    return render(request, 'boutique/confirmation_commande.html', {
        'titre': 'Commande Confirmée !',
        'commande': commande,
    })


@login_required
def historique_commandes_view(request):
    """Historique des commandes de l'utilisateur."""
    commandes = Commande.objects.filter(client=request.user).order_by('-created_at')
    return render(request, 'boutique/historique_commandes.html', {
        'titre': 'Mes Commandes',
        'commandes': commandes,
    })


@login_required
def detail_commande_view(request, pk):
    """Détail d'une commande spécifique."""
    commande = get_object_or_404(Commande, pk=pk, client=request.user)
    return render(request, 'boutique/detail_commande.html', {
        'titre': f'Commande {commande.numero}',
        'commande': commande,
    })
