"""
Modèle utilisateur étendu pour la Ferme Kaydara.
"""
from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    """Utilisateur personnalisé avec gestion des rôles Admin / Client."""

    ROLE_CHOICES = [
        ('admin',  'Administrateur'),
        ('client', 'Client'),
    ]

    email      = models.EmailField(unique=True, verbose_name='Email')
    role       = models.CharField(max_length=10, choices=ROLE_CHOICES,
                                   default='client', verbose_name='Rôle')
    telephone  = models.CharField(max_length=20, blank=True, verbose_name='Téléphone')
    adresse    = models.TextField(blank=True, verbose_name='Adresse')
    photo      = models.ImageField(upload_to='users/photos/', blank=True, null=True,
                                    verbose_name='Photo de profil')
    date_naissance = models.DateField(blank=True, null=True, verbose_name='Date de naissance')

    # date_joined héritée d'AbstractUser

    def is_admin_role(self):
        return self.role == 'admin' or self.is_staff

    def __str__(self):
        return f"{self.get_full_name() or self.username} ({self.get_role_display()})"

    class Meta:
        verbose_name = 'Utilisateur'
        verbose_name_plural = 'Utilisateurs'
        ordering = ['-date_joined']
