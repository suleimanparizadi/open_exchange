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

        constraint = [
            models.UniqueConstraint(fields=['user', 'asset'],
                                    name="unique_user_asset_wallet"),                                    
        ]
        ordering = ['asset_symbol']

        