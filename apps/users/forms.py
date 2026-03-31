"""Formulaires Utilisateurs"""
from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser

class InscriptionForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Email')
    first_name = forms.CharField(max_length=50, required=True, label='Prénom')
    last_name = forms.CharField(max_length=50, required=True, label='Nom')
    telephone = forms.CharField(max_length=20, required=False, label='Téléphone')

    class Meta:
        model = CustomUser
        fields = ['username', 'first_name', 'last_name', 'email', 'telephone', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

class ConnexionForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs['class'] = 'form-control'
        self.fields['username'].label = "Nom d'utilisateur"
        self.fields['password'].widget.attrs['class'] = 'form-control'
        self.fields['password'].label = 'Mot de passe'

class ProfilForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'email', 'telephone', 'adresse', 'photo']
        widgets = {field: forms.TextInput(attrs={'class': 'form-control'})
                   for field in ['first_name', 'last_name', 'email', 'telephone']}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if not isinstance(field.widget, (forms.FileInput,)):
                field.widget.attrs['class'] = 'form-control'
        self.fields['adresse'].widget = forms.Textarea(attrs={'class': 'form-control', 'rows': 3})
