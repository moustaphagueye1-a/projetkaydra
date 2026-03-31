from django.contrib import admin
from django.utils.html import format_html
from .models import LotProduit, Parcelle, Producteur


@admin.register(Parcelle)
class ParcelleAdmin(admin.ModelAdmin):
    list_display = ['nom', 'localisation', 'superficie']


@admin.register(Producteur)
class ProducteurAdmin(admin.ModelAdmin):
    list_display = ['nom', 'village', 'promotion']
    search_fields = ['nom', 'village']


@admin.register(LotProduit)
class LotProduitAdmin(admin.ModelAdmin):
    list_display = ['nom_produit', 'producteur', 'parcelle', 'methode_production',
                    'date_production', 'apercu_qr']
    list_filter = ['methode_production', 'parcelle']
    search_fields = ['nom_produit']
    readonly_fields = ['code_unique', 'qr_code', 'apercu_qr_detail']

    def apercu_qr(self, obj):
        if obj.qr_code:
            return format_html('<img src="{}" height="40"/>', obj.qr_code.url)
        return '-'
    apercu_qr.short_description = 'QR Code'

    def apercu_qr_detail(self, obj):
        if obj.qr_code:
            return format_html('<img src="{}" height="200"/>', obj.qr_code.url)
        return 'Sera généré automatiquement à la sauvegarde.'
    apercu_qr_detail.short_description = 'Aperçu QR Code'
