from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('',           views.accueil_view,   name='accueil'),
    path('a-propos/',  views.a_propos_view,  name='a_propos'),
    path('activites/', views.activites_view, name='activites'),
    path('contact/',   views.contact_view,   name='contact'),
    path('impact/',    views.impact_view,    name='impact'),
]
