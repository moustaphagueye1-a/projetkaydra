from django import forms
from .models import Inscription


class InscriptionForm(forms.ModelForm):
    """Formulaire d'inscription à une formation."""
    class Meta:
        model  = Inscription
        fields = ['niveau_scolaire', 'experience_agricole', 'motivation',
                  'village', 'superficie_terre', 'engagement_famille']
        widgets = {
            'experience_agricole': forms.Textarea(attrs={
                'rows': 3,
                'placeholder': "Décrivez votre expérience dans l'agriculture..."
            }),
            'motivation': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Pourquoi souhaitez-vous rejoindre cette formation ? Quel est votre projet ?'
            }),
            'village': forms.TextInput(attrs={'placeholder': 'Votre village ou commune'}),
        }
        labels = {
            'niveau_scolaire':     'Niveau scolaire',
            'experience_agricole': 'Expérience agricole',
            'motivation':          'Motivation / Projet',
            'village':             "Village / Commune d'origine",
            'superficie_terre':    'Superficie de terre disponible (hectares)',
            'engagement_famille':  "Ma famille s'engage à me donner au moins 1 ha de terre",
        }
