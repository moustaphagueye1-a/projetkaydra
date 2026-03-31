from django.urls import path
from . import views

app_name = 'tourisme'

urlpatterns = [
    path('',                     views.liste_visites_view,   name='liste_visites'),
    path('<int:pk>/',             views.detail_visite_view,   name='detail_visite'),
    path('<int:pk>/reserver/',    views.reserver_visite_view, name='reserver_visite'),
    path('mes-reservations/',     views.mes_reservations_view, name='mes_reservations'),
]
