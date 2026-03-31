from django.contrib import admin
from .models import Categorie, Produit, Commande, ArticleCommande, Panier


@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ['nom', 'icone']
    search_fields = ['nom']


class ArticleCommandeInline(admin.TabularInline):
    model = ArticleCommande
    extra = 0
    readonly_fields = ['nom_produit', 'prix_unitaire', 'quantite']


@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ['nom', 'categorie', 'prix', 'stock', 'disponible', 'bio']
    list_filter = ['categorie', 'disponible', 'bio']
    search_fields = ['nom']
    list_editable = ['prix', 'stock', 'disponible']


@admin.register(Commande)
class CommandeAdmin(admin.ModelAdmin):
    list_display = ['numero', 'client', 'statut', 'montant_total', 'mode_paiement', 'created_at']
    list_filter = ['statut', 'mode_paiement']
    search_fields = ['numero', 'client__username']
    list_editable = ['statut']
    inlines = [ArticleCommandeInline]
    readonly_fields = ['numero', 'created_at']
