from django.urls import path
from apps.assets.api.views.assets_view import AssetListView, TradingPairListView

url_pattern = [
    path("api/assets/", AssetListView.as_view(), name="asset_view"),
    path("api/pairs/", TradingPairListView.as_view(), name="trading_pair_view"),
]