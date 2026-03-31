from django.urls import path
from . import views

app_name = 'formations'

urlpatterns = [
    path('',                         views.liste_formations_view,    name='liste_formations'),
    path('<int:pk>/',                 views.detail_formation_view,    name='detail_formation'),
    path('<int:pk>/inscription/',     views.inscription_formation_view, name='inscription_formation'),
    path('mes-inscriptions/',         views.mes_inscriptions_view,    name='mes_inscriptions'),
    path('promotions/',               views.promotions_view,          name='promotions'),
]
