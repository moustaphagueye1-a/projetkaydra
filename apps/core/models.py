"""
Modèles de l'app core — Contenu vitrine de la Ferme Kaydara
"""
from django.db import models


class Actualite(models.Model):
    """Actualités / nouvelles de la ferme."""
    titre = models.CharField(max_length=200, verbose_name='Titre')
    contenu = models.TextField(verbose_name='Contenu')
    image = models.ImageField(upload_to='actualites/', blank=True, null=True)
    date_publication = models.DateTimeField(auto_now_add=True)
    publie = models.BooleanField(default=True, verbose_name='Publié')

    class Meta:
        verbose_name = 'Actualité'
        verbose_name_plural = 'Actualités'
        ordering = ['-date_publication']

    def __str__(self):
        return self.titre


class Partenaire(models.Model):
    """Partenaires de la ferme."""
    nom = models.CharField(max_length=200, verbose_name='Nom')
    logo = models.ImageField(upload_to='partenaires/', blank=True, null=True)
    site_web = models.URLField(blank=True, verbose_name='Site web')
    description = models.TextField(blank=True)
    ordre = models.IntegerField(default=0)

    class Meta:
        verbose_name = 'Partenaire'
        verbose_name_plural = 'Partenaires'
        ordering = ['ordre', 'nom']

    def __str__(self):
        return self.nom


class MembreEquipe(models.Model):
    """Membres de l'équipe de la ferme."""
    nom = models.CharField(max_length=200, verbose_name='Nom complet')
    poste = models.CharField(max_length=200, verbose_name='Poste')
    photo = models.ImageField(upload_to='equipe/', blank=True, null=True)
    bio = models.TextField(blank=True, verbose_name='Biographie')
    email = models.EmailField(blank=True)
    ordre = models.IntegerField(default=0)

    class Meta:
        verbose_name = "Membre de l'équipe"
        verbose_name_plural = "Membres de l'équipe"
        ordering = ['ordre', 'nom']

    def __str__(self):
        return f"{self.nom} — {self.poste}"


class Temoignage(models.Model):
    """Témoignages d'apprenants ou visiteurs."""
    nom = models.CharField(max_length=200)
    texte = models.TextField(verbose_name='Témoignage')
    photo = models.ImageField(upload_to='temoignages/', blank=True, null=True)
    village = models.CharField(max_length=100, blank=True)
    annee = models.IntegerField(blank=True, null=True, verbose_name='Année de formation')
    publie = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Témoignage'
        verbose_name_plural = 'Témoignages'

    def __str__(self):
        return f"{self.nom} — {self.village}"


class StatistiqueFerme(models.Model):
    """Statistiques clés affichées sur la page d'accueil."""
    libelle = models.CharField(max_length=100, verbose_name='Libellé')
    valeur = models.CharField(max_length=50, verbose_name='Valeur')
    icone = models.CharField(max_length=50, default='bi-star', verbose_name='Icône Bootstrap')
    couleur = models.CharField(max_length=30, default='success')
    ordre = models.IntegerField(default=0)

    class Meta:
        verbose_name = 'Statistique'
        verbose_name_plural = 'Statistiques'
        ordering = ['ordre']

    def __str__(self):
        return f"{self.libelle}: {self.valeur}"
