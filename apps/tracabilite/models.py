"""
Modèles de traçabilité produits avec génération de QR Code - Ferme Kaydara
"""
import qrcode
import io
import uuid
from django.db import models
from django.core.files.base import ContentFile


class Parcelle(models.Model):
    """Parcelle agricole de la ferme."""
    nom = models.CharField(max_length=100, verbose_name='Nom / Référence')
    localisation = models.CharField(max_length=200, verbose_name='Localisation',
                                     default='Ferme Kaydara, Fimela, Sénégal')
    superficie = models.DecimalField(max_digits=6, decimal_places=2,
                                      verbose_name='Superficie (ha)', default=0)
    description = models.TextField(blank=True, verbose_name='Description')

    class Meta:
        verbose_name = 'Parcelle'
        verbose_name_plural = 'Parcelles'

    def __str__(self):
        return self.nom


class Producteur(models.Model):
    """Producteur / jeune agriculteur formé à la ferme."""
    nom = models.CharField(max_length=200, verbose_name='Nom complet')
    village = models.CharField(max_length=200, verbose_name="Village d'origine")
    photo = models.ImageField(upload_to='producteurs/', blank=True, null=True)
    promotion = models.IntegerField(blank=True, null=True, verbose_name='Promotion (année)')
    bio = models.TextField(blank=True, verbose_name='Biographie')

    class Meta:
        verbose_name = 'Producteur'
        verbose_name_plural = 'Producteurs'

    def __str__(self):
        return self.nom


class LotProduit(models.Model):
    """Lot de produit traçable avec QR Code généré automatiquement."""
    METHODE_CHOICES = [
        ('bio', 'Agriculture biologique'),
        ('agroecologie', 'Agro-écologie'),
        ('permaculture', 'Permaculture'),
        ('traditionnel', 'Agriculture traditionnelle'),
    ]

    code_unique = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    nom_produit = models.CharField(max_length=200, verbose_name='Nom du produit')
    parcelle = models.ForeignKey(Parcelle, on_delete=models.SET_NULL, null=True, blank=True,
                                  verbose_name='Parcelle de production')
    producteur = models.ForeignKey(Producteur, on_delete=models.SET_NULL, null=True, blank=True,
                                    verbose_name='Producteur')
    methode_production = models.CharField(max_length=20, choices=METHODE_CHOICES,
                                           default='agroecologie',
                                           verbose_name='Méthode de production')
    date_production = models.DateField(verbose_name='Date de production / récolte')
    date_expiration = models.DateField(blank=True, null=True, verbose_name="Date d'expiration")
    description = models.TextField(blank=True, verbose_name='Description du lot')
    certifications = models.TextField(blank=True, verbose_name='Certifications')
    image = models.ImageField(upload_to='tracabilite/produits/', blank=True, null=True)
    qr_code = models.ImageField(upload_to='tracabilite/qrcodes/', blank=True, null=True,
                                 verbose_name='QR Code')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Lot de produit'
        verbose_name_plural = 'Lots de produits'
        ordering = ['-date_production']

    def __str__(self):
        return f"{self.nom_produit} — {self.date_production}"

    def get_url_tracabilite(self):
        return f"/tracabilite/produit/{self.code_unique}/"

    def generer_qr_code(self, base_url='http://localhost'):
        """Génère et sauvegarde le QR Code pointant vers la fiche de traçabilité."""
        url = f"{base_url}{self.get_url_tracabilite()}"
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_M,
            box_size=10,
            border=4,
        )
        qr.add_data(url)
        qr.make(fit=True)
        img = qr.make_image(fill_color="#1b4332", back_color="white")
        buffer = io.BytesIO()
        img.save(buffer, format='PNG')
        buffer.seek(0)
        filename = f"qr_{self.code_unique}.png"
        # save=False pour éviter la récursion dans save()
        self.qr_code.save(filename, ContentFile(buffer.getvalue()), save=False)
        return filename

    def save(self, *args, **kwargs):
        """Génère automatiquement le QR code lors de la première création."""
        is_new = self.pk is None
        super().save(*args, **kwargs)
        # Génère le QR code seulement à la création et s'il n'existe pas
        if is_new and not self.qr_code:
            try:
                self.generer_qr_code()
                # Mise à jour directe pour éviter la récursion
                LotProduit.objects.filter(pk=self.pk).update(qr_code=self.qr_code.name)
            except Exception as e:
                # Ne pas faire échouer la sauvegarde si QR génération échoue
                print(f"Attention: Impossible de générer le QR code: {e}")
