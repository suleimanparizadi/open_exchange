from rest_framework import serializers
from apps.assets.models import assets

class AssetSerializer(serializers.ModelSerializer):
    class Meta:
        model = assets.Asset
        fields = ["symbol", "name", "decimals", "asset_type"]


class TradingPairSerializer(serializers.ModelSerializer):
    base_asset = serializers.CharField(source="base_asset.symbol", read_only=True)
    quote_asset = serializers.CharField(source="quote_asset.symbol", read_only=True)

    class Meta:
        model = assets.TradingPair
        fields = ["symbol", "base_asset", "quote_asset"]