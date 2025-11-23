# ipo/serializers.py

from rest_framework import serializers
from .models import IPO, Broker, SharkInvestor


class IPOSerializer(serializers.ModelSerializer):
    listing_gain = serializers.ReadOnlyField()
    current_return = serializers.ReadOnlyField()
    
    class Meta:
        model = IPO
        fields = [
            'id', 'company_name', 'logo', 'price_band',
            'open_date', 'close_date', 'issue_size', 'issue_type',
            'listing_date', 'status', 'ipo_price', 'listing_price',
            'listing_gain', 'current_market_price', 'current_return',
            'rhp_pdf', 'drhp_pdf', 'created_at', 'updated_at'
        ]


class BrokerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Broker
        fields = [
            'id', 'name', 'logo', 'description',
            'google_rating', 'playstore_rating',
            'account_opening_charge', 'account_maintenance_charge',
            'equity_delivery_brokerage', 'equity_intraday_brokerage',
            'equity_futures_brokerage', 'equity_options_brokerage',
            'has_equity', 'has_commodity', 'has_currency',
            'has_futures', 'has_options', 'has_mutual_funds', 'has_ipo',
            'trading_platforms', 'customer_support', 'website',
            'active_clients', 'is_active', 'created_at', 'updated_at'
        ]


class BrokerListSerializer(serializers.ModelSerializer):
    """Simplified serializer for list view"""
    class Meta:
        model = Broker
        fields = [
            'id', 'name', 'logo', 'google_rating', 'playstore_rating',
            'account_opening_charge', 'equity_delivery_brokerage',
            'has_equity', 'has_commodity', 'has_currency',
            'has_futures', 'has_options', 'has_mutual_funds',
            'active_clients', 'website'
        ]


class SharkInvestorSerializer(serializers.ModelSerializer):
    class Meta:
        model = SharkInvestor
        fields = [
            'id', 'name', 'photo', 'title', 'company',
            'net_worth', 'bio', 'linkedin', 'twitter', 'website',
            'total_investments', 'total_deals', 'is_active', 'created_at'
        ]