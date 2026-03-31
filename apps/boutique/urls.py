from django.urls import path
from . import views

app_name = 'boutique'

urlpatterns = [
    path('',                              views.catalogue_view,             name='catalogue'),
    path('produit/<int:pk>/',             views.detail_produit_view,        name='detail_produit'),
    path('panier/',                       views.panier_view,                name='panier'),
    path('panier/ajouter/<int:pk>/',      views.ajouter_panier_view,        name='ajouter_panier'),
    path('panier/supprimer/<int:article_id>/', views.supprimer_article_view, name='supprimer_article'),
    path('panier/modifier/<int:article_id>/',  views.modifier_quantite_view, name='modifier_quantite'),
    path('commande/',                     views.checkout_view,              name='checkout'),
    path('commande/<int:pk>/confirmation/', views.confirmation_commande_view, name='confirmation_commande'),
    path('commandes/',                    views.historique_commandes_view,  name='historique_commandes'),
    path('commandes/<int:pk>/',           views.detail_commande_view,       name='detail_commande'),
]
