from rest_framework import generics, permissions
from apps.assets.api.serializer import asset_serializer
from apps.assets.models.assets import Asset, TradingPair




class AssetListView(generics.ListAPIView):
    queryset = Asset.objects.get(is_active= True)
    serializer_class = asset_serializer.AssetSerializer
    permission_classes = [permissions.AllowAny]


class TradingPairListView(generics.ListAPIView):
    queryset = TradingPair.objects.get(is_active=True).select_related(
        "base_asset", "quote_asset"
    )
    serializer_class = asset_serializer.TradingPairSerializer
    permission_classes = [permissions.AllowAny]


