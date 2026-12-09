from django.db import models




class Asset(models.Model):

    class AssetType(models.TextChoices):
        CRYPTO = "CRYPTO", "Cryptocurrency"
        FIAT = "FIAT", "Fiat Currency"

    name = models.CharField(max_length=124, unique=True)
    decimals = models.PositiveSmallIntegerField()
    symbol = models.CharField(max_length=20, unique=True)
    asset_type = models.CharField(max_length=25, choices=AssetType.choices)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["symbol"]
        verbose_name = 'Asset'
        verbose_name_plural = 'Assets'


    def __str__(self):
        return self.symbol


    

class TradingPair(models.Model):

    base_asset = models.ForeignKey(Asset,
                                    on_delete=models.PROTECT,
                                    related_name="base_pair")

    quote_asset = models.ForeignKey(Asset,
                                    on_delete=models.PROTECT,
                                    related_name="quote_pair")
    is_active = models.BooleanField(default=True)
    symbol = models.CharField(max_length=41, unique=True) 


    class Meta:
        ordering = ['symbol']
        constraints = [ #to avoid conflicts later on matching engine
            models.UniqueConstraint(
                fields=['base_asset', 'quote_asset'], name='unique_trading_pair'
            ),
            models.CheckConstraint(
                condition=~models.Q(base_asset=models.F('quote_asset')), 
                name="pair_assets_must_differ"
            )
        ]

    def save(self, *args, **kwargs):
        if not self.symbol:
            self.symbol = f"{self.base_asset.symbol}/{self.quote_asset.symbol}"

        super().save(*args, **kwargs)

    def __str__(self):
        return self.symbol


    