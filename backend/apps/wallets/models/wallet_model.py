from django.db import models
from django.contrib.auth import get_user_model

from apps.assets.models.assets import Asset


User = get_user_model()



class Wallet(models.Model):

    user = models.ForeignKey(User,
                              on_delete=models.PROTECT, 
                              related_name='wallets')
    asset = models.ForeignKey(Asset, 
                              on_delete=models.PROTECT,
                              related_name="wallets")

    available_balance = models.DecimalField(max_digits=36, decimal_places=18)
    locked_balance = models.DecimalField(max_digits=36, decimal_places=18)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    class Meta:

        constraints = [
            models.UniqueConstraint(
                fields=['user', 'asset'],
                name="unique_user_asset_wallets"
                                    )
                                    ]
        ordering = ['asset__symbol']



    @property
    def total_balance(self):
        return self.available_balance + self.locked_balance