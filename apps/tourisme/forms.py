from django import forms
from .models import Reservation


class ReservationForm(forms.ModelForm):
    """Formulaire de réservation d'une visite."""
    class Meta:
        model  = Reservation
        fields = ['date_visite', 'nombre_personnes', 'telephone', 'message']
        widgets = {
            'date_visite': forms.DateInput(attrs={'type': 'date'}),
            'message': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': 'Langue préférée, demandes spéciales...'
            }),
            'telephone': forms.TextInput(attrs={'placeholder': '+221 XX XXX XX XX'}),
        }
        labels = {
            'date_visite':      'Date souhaitée',
            'nombre_personnes': 'Nombre de personnes',
            'telephone':        'Téléphone de contact',
            'message':          'Message (optionnel)',
        }
