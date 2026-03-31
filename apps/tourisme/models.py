"""
Modèles Agro-Tourisme — Ferme Kaydara
"""
from django.db import models
from django.conf import settings


class VisiteTouristique(models.Model):
    """Type de visite ou activité touristique proposée."""
    nom = models.CharField(max_length=200, verbose_name='Nom de la visite')
    description = models.TextField(verbose_name='Description')
    duree = models.CharField(max_length=100, verbose_name='Durée', default='2 heures')
    prix = models.DecimalField(max_digits=10, decimal_places=0,
                                verbose_name='Prix par personne (FCFA)')
    prix_groupe = models.DecimalField(max_digits=10, decimal_places=0,
                                       blank=True, null=True,
                                       verbose_name='Prix groupe (FCFA)')
    capacite_max = models.IntegerField(default=20, verbose_name='Capacité maximale')
    image = models.ImageField(upload_to='tourisme/', blank=True, null=True)
    inclus = models.TextField(blank=True, verbose_name='Ce qui est inclus')
    programme = models.TextField(blank=True, verbose_name='Programme de la visite')
    active = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Visite touristique'
        verbose_name_plural = 'Visites touristiques'

    def __str__(self):
        return self.nom


class DisponibiliteCalendrier(models.Model):
    """Disponibilité dans le calendrier des visites."""
    visite = models.ForeignKey(VisiteTouristique, on_delete=models.CASCADE,
                                related_name='disponibilites')
    date = models.DateField(verbose_name='Date')
    places_restantes = models.IntegerField(verbose_name='Places restantes')
    disponible = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Disponibilité'
        verbose_name_plural = 'Disponibilités'
        unique_together = ['visite', 'date']
        ordering = ['date']

    def __str__(self):
        return f"{self.visite.nom} — {self.date}"


class Reservation(models.Model):
    """Réservation d'une visite touristique."""
    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('confirmee',  'Confirmée'),
        ('annulee',    'Annulée'),
        ('effectuee',  'Effectuée'),
    ]

    visiteur = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                  related_name='reservations')
    visite = models.ForeignKey(VisiteTouristique, on_delete=models.CASCADE,
                                related_name='reservations')
    date_visite = models.DateField(verbose_name='Date de visite souhaitée')
    nombre_personnes = models.IntegerField(default=1, verbose_name='Nombre de personnes')
    statut = models.CharField(max_length=15, choices=STATUT_CHOICES,
                               default='en_attente', verbose_name='Statut')
    telephone = models.CharField(max_length=20, verbose_name='Téléphone')
    message = models.TextField(blank=True, verbose_name='Message / Demande spéciale')
    montant_total = models.DecimalField(max_digits=10, decimal_places=0,
                                         verbose_name='Montant total (FCFA)', default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Réservation'
        verbose_name_plural = 'Réservations'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.visiteur.username} — {self.visite.nom} ({self.date_visite})"

    def save(self, *args, **kwargs):
        if not self.montant_total:
            self.montant_total = self.visite.prix * self.nombre_personnes
        super().save(*args, **kwargs)


class InfoTouristique(models.Model):
    """Informations pratiques pour les touristes."""
    titre = models.CharField(max_length=200)
    contenu = models.TextField()
    icone = models.CharField(max_length=50, default='bi-info-circle')
    ordre = models.IntegerField(default=0)

    class Meta:
        verbose_name = 'Info touristique'
        verbose_name_plural = 'Infos touristiques'
        ordering = ['ordre']

    def __str__(self):
        return self.titre
