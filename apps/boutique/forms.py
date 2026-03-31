from django import forms
from .models import Commande


class CommandeForm(forms.ModelForm):
    """Formulaire de finalisation de commande."""
    class Meta:
        model = Commande
        fields = ['adresse_livraison', 'telephone', 'mode_paiement', 'notes']
        widgets = {
            'adresse_livraison': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Votre adresse complète de livraison'}),
            'telephone': forms.TextInput(attrs={'placeholder': '+221 XX XXX XX XX'}),
            'notes': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Instructions spéciales...'}),
        }
        labels = {
            'adresse_livraison': 'Adresse de livraison',
            'telephone': 'Téléphone',
            'mode_paiement': 'Mode de paiement',
            'notes': 'Notes (optionnel)',
        }
