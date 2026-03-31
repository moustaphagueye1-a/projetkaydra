from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('inscription/', views.inscription_view,  name='inscription'),
    path('login/',       views.connexion_view,    name='connexion'),
    path('logout/',      views.deconnexion_view,  name='deconnexion'),
    path('dashboard/',   views.dashboard_view,    name='dashboard'),
    path('profil/',      views.profil_view,       name='profil'),
]
