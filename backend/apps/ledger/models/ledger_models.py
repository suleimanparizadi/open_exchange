from django.db import models
from apps.wallets.models.wallet_model import Wallet
from apps.assets.models.assets import Asset



class LedgerAccount(models.Model):

    class AccountType(models.TextChoices):
        USER = "USER"
        SYSTEM_EQUITY = "SYSTEM_EQUITY"
        FEE = "FEE_REVENUE"


    account_type = models.CharField(choices=AccountType, max_length=25)
    wallet = models.OneToOneField(Wallet, null=True, blank=True, related_name="ledger_account", unique=True)
    asset = models.ForeignKey(Asset, on_delete=models.PROTECT, related_name="ledger_asset")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        constraints = [
            # For any row where wallet is not null, the wallet value must be unique
            models.UniqueConstraint(fields=["wallet"],
                                    condition=models.Q(Wallet__isnull=False),
                                    name="one_account_per_wallet"),

            models.UniqueConstraint(fields=["account_typ", "asset"],
                                    condition=models.Q(wallet__isnull=True),
                                    name="one_system_account_per_type_asset")
                ]


    def __str__(self):
        return f"{self.account_type} - {self.asset.symbol} - {self.wallet.id}"

    