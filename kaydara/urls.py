"""
URLs principales du projet Kaydara
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# Personnalisation de l'interface d'administration
admin.site.site_header  = "🌿 Administration — Ferme Kaydara"
admin.site.site_title   = "Kaydara Admin"
admin.site.index_title  = "Tableau de bord administrateur"

urlpatterns = [
    path('admin/',        admin.site.urls),
    path('',              include('core.urls')),
    path('boutique/',     include('boutique.urls')),
    path('formations/',   include('formations.urls')),
    path('tourisme/',     include('tourisme.urls')),
    path('tracabilite/',  include('tracabilite.urls')),
    path('users/',        include('users.urls')),
]

# Servir les médias et statiques en mode DEBUG
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
