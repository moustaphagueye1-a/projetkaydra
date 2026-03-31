"""
Modèles e-commerce de la boutique Kaydara
"""
import random
from django.db import models
from django.conf import settings
from django.utils import timezone


class Categorie(models.Model):
    """Catégorie de produits."""
    nom = models.CharField(max_length=100, verbose_name='Nom')
    description = models.TextField(blank=True)
    icone = models.CharField(max_length=50, default='bi-bag', verbose_name='Icône Bootstrap')

    class Meta:
        verbose_name = 'Catégorie'
        verbose_name_plural = 'Catégories'
        ordering = ['nom']

    def __str__(self):
        return self.nom


class Produit(models.Model):
    """Produit de la boutique."""
    nom = models.CharField(max_length=200, verbose_name='Nom du produit')
    categorie = models.ForeignKey(Categorie, on_delete=models.SET_NULL, null=True,
                                   blank=True, related_name='produits')
    description = models.TextField(verbose_name='Description')
    prix = models.DecimalField(max_digits=10, decimal_places=0, verbose_name='Prix (FCFA)')
    image = models.ImageField(upload_to='produits/', blank=True, null=True)
    stock = models.IntegerField(default=0, verbose_name='Stock disponible')
    disponible = models.BooleanField(default=True)
    unite = models.CharField(max_length=50, default='kg', verbose_name='Unité')
    origine = models.CharField(max_length=200, default='Ferme Kaydara, Fimela')
    bio = models.BooleanField(default=True, verbose_name='Produit biologique')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Produit'
        verbose_name_plural = 'Produits'
        ordering = ['-created_at']

    def __str__(self):
        return self.nom


class Panier(models.Model):
    """Panier d'achat lié à la session ou à l'utilisateur connecté."""
    session_key = models.CharField(max_length=40, blank=True, null=True)
    client = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                blank=True, null=True, related_name='paniers')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Panier'
        verbose_name_plural = 'Paniers'

    def __str__(self):
        return f"Panier #{self.id}"

    def total(self):
        return sum(item.sous_total() for item in self.articles.all())

    def nombre_articles(self):
        return sum(item.quantite for item in self.articles.all())


class ArticlePanier(models.Model):
    """Article dans un panier."""
    panier = models.ForeignKey(Panier, on_delete=models.CASCADE, related_name='articles')
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    quantite = models.IntegerField(default=1)

    class Meta:
        verbose_name = 'Article du panier'
        unique_together = ['panier', 'produit']

    def sous_total(self):
        return self.produit.prix * self.quantite

    def __str__(self):
        return f"{self.quantite}× {self.produit.nom}"


class Commande(models.Model):
    """Commande client."""
    STATUT_CHOICES = [
        ('en_attente',    'En attente de paiement'),
        ('payee',         'Payée'),
        ('en_preparation','En préparation'),
        ('expediee',      'Expédiée'),
        ('livree',        'Livrée'),
        ('annulee',       'Annulée'),
    ]
    PAIEMENT_CHOICES = [
        ('wave',        'Wave'),
        ('orange_money','Orange Money'),
        ('especes',     'Espèces à la livraison'),
        ('simulation',  'Paiement simulé'),
    ]

    client = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                related_name='commandes')
    numero = models.CharField(max_length=20, unique=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_attente')
    mode_paiement = models.CharField(max_length=20, choices=PAIEMENT_CHOICES, default='simulation')
    adresse_livraison = models.TextField(verbose_name='Adresse de livraison')
    telephone = models.CharField(max_length=20)
    montant_total = models.DecimalField(max_digits=12, decimal_places=0, default=0)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Commande'
        verbose_name_plural = 'Commandes'
        ordering = ['-created_at']

    def __str__(self):
        return f"Commande {self.numero} — {self.client.username}"

    def save(self, *args, **kwargs):
        if not self.numero:
            ts = timezone.now().strftime('%Y%m%d')
            self.numero = f"KAY-{ts}-{random.randint(1000, 9999)}"
        super().save(*args, **kwargs)


class ArticleCommande(models.Model):
    """Ligne d'article dans une commande (snapshot au moment de la commande)."""
    commande = models.ForeignKey(Commande, on_delete=models.CASCADE, related_name='articles')
    produit = models.ForeignKey(Produit, on_delete=models.SET_NULL, null=True)
    nom_produit = models.CharField(max_length=200)
    prix_unitaire = models.DecimalField(max_digits=10, decimal_places=0)
    quantite = models.IntegerField()

    def sous_total(self):
        return self.prix_unitaire * self.quantite

    def __str__(self):
        return f"{self.nom_produit} × {self.quantite}"
