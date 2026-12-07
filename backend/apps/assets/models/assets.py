from django.db import models




class Asset(models.Model):

    class AssetType(models.TextChoices):
        CRYPTO = "CRYPTO", "Cryptocurrency"
        FIAT = "FIAT", "Fiat Currency"

    name = models.CharField(max_length=124, unique=True)
    decimals = models.PositiveSmallIntegerField(default=8)
    symbol = models.CharField(max_length=20, unique=True)
    assets_type = models.CharField(max_length=25, choices=AssetsType.choices)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["symbol"]
        verbose_name = 'Symbol'
        verbose_name_plural = 'Symbols'


    def __str__(self):
        return self.symbol


    


