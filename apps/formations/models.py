"""
Modèles de l'app formations — Ferme Kaydara
"""
from django.db import models
from django.conf import settings


class Formation(models.Model):
    """Formation proposée par la ferme."""
    TYPE_CHOICES = [
        ('longue', 'Formation longue (9 mois)'),
        ('courte', 'Stage court (8-10 jours)'),
    ]

    nom = models.CharField(max_length=200, verbose_name='Nom de la formation')
    type_formation = models.CharField(max_length=10, choices=TYPE_CHOICES,
                                       default='longue')
    description = models.TextField()
    objectifs = models.TextField(verbose_name='Objectifs pédagogiques')
    programme = models.TextField(blank=True, verbose_name='Programme détaillé')
    duree = models.CharField(max_length=100, verbose_name='Durée')
    image = models.ImageField(upload_to='formations/', blank=True, null=True)
    places_disponibles = models.IntegerField(default=20)
    cout = models.DecimalField(max_digits=10, decimal_places=0, default=0,
                                verbose_name='Coût (FCFA)')
    date_debut = models.DateField(blank=True, null=True)
    date_fin = models.DateField(blank=True, null=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Formation'
        verbose_name_plural = 'Formations'
        ordering = ['-created_at']

    def __str__(self):
        return self.nom

    def places_restantes(self):
        inscrites = self.inscriptions.filter(
            statut__in=['approuvee', 'en_cours']
        ).count()
        return max(0, self.places_disponibles - inscrites)


class Inscription(models.Model):
    """Inscription d'un apprenant à une formation."""
    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('approuvee',  'Approuvée'),
        ('en_cours',   'En cours'),
        ('terminee',   'Terminée'),
        ('annulee',    'Annulée'),
    ]
    NIVEAU_CHOICES = [
        ('aucun',     'Sans niveau scolaire'),
        ('primaire',  'Primaire'),
        ('college',   'Collège'),
        ('lycee',     'Lycée'),
        ('superieur', 'Supérieur'),
    ]

    apprenant = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,
                                   related_name='inscriptions')
    formation = models.ForeignKey(Formation, on_delete=models.CASCADE,
                                   related_name='inscriptions')
    statut = models.CharField(max_length=15, choices=STATUT_CHOICES, default='en_attente')
    date_inscription = models.DateTimeField(auto_now_add=True)
    niveau_scolaire = models.CharField(max_length=15, choices=NIVEAU_CHOICES, default='aucun')
    experience_agricole = models.TextField(blank=True)
    motivation = models.TextField(verbose_name='Lettre de motivation')
    village = models.CharField(max_length=200, verbose_name="Village / Commune")
    superficie_terre = models.DecimalField(max_digits=6, decimal_places=2,
                                            blank=True, null=True,
                                            verbose_name='Superficie disponible (ha)')
    engagement_famille = models.BooleanField(default=False)
    notes_admin = models.TextField(blank=True)
    attestation_remise = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Inscription'
        verbose_name_plural = 'Inscriptions'
        unique_together = ['apprenant', 'formation']
        ordering = ['-date_inscription']

    def __str__(self):
        return f"{self.apprenant.get_full_name()} → {self.formation.nom}"


class Promotion(models.Model):
    """Promotion annuelle d'apprenants."""
    annee = models.IntegerField(verbose_name='Année')
    description = models.TextField(blank=True)
    photo = models.ImageField(upload_to='promotions/', blank=True, null=True)
    nombre_apprenants = models.IntegerField(default=0)

    class Meta:
        verbose_name = 'Promotion'
        verbose_name_plural = 'Promotions'
        ordering = ['-annee']

    def __str__(self):
        return f"Promotion {self.annee}"
