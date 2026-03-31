from django.urls import path
from . import views

app_name = 'tracabilite'

urlpatterns = [
    path('',                              views.liste_lots_view,        name='liste_lots'),
    path('produit/<uuid:code_unique>/',   views.fiche_tracabilite_view, name='fiche_tracabilite'),
]
