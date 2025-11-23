# ipo/admin.py

from django.contrib import admin
from .models import IPO, Broker, SharkInvestor


@admin.register(IPO)
class IPOAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'status', 'open_date', 'close_date', 'issue_size']
    list_filter = ['status', 'issue_type', 'open_date']
    search_fields = ['company_name', 'issue_type']
    date_hierarchy = 'open_date'
    ordering = ['-open_date']


@admin.register(Broker)
class BrokerAdmin(admin.ModelAdmin):
    list_display = [
        'name', 'google_rating', 'playstore_rating', 
        'account_opening_charge', 'active_clients', 'is_active'
    ]
    list_filter = ['is_active', 'has_equity', 'has_commodity', 'has_mutual_funds']
    search_fields = ['name']
    ordering = ['-active_clients']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'logo', 'description', 'website', 'is_active')
        }),
        ('Ratings', {
            'fields': ('google_rating', 'playstore_rating')
        }),
        ('Charges', {
            'fields': (
                'account_opening_charge', 'account_maintenance_charge',
                'equity_delivery_brokerage', 'equity_intraday_brokerage',
                'equity_futures_brokerage', 'equity_options_brokerage'
            )
        }),
        ('Features', {
            'fields': (
                'has_equity', 'has_commodity', 'has_currency',
                'has_futures', 'has_options', 'has_mutual_funds', 'has_ipo'
            )
        }),
        ('Additional Info', {
            'fields': ('trading_platforms', 'customer_support', 'active_clients')
        }),
    )


@admin.register(SharkInvestor)
class SharkInvestorAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'company', 'net_worth', 'total_investments', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name', 'company']
    ordering = ['name']