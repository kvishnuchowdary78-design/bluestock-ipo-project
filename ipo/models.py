# ipo/models.py

from django.db import models

class IPO(models.Model):
    STATUS_CHOICES = [
        ('upcoming', 'Upcoming'),
        ('ongoing', 'Ongoing'),
        ('listed', 'Listed'),
    ]
    
    company_name = models.CharField(max_length=255)
    logo = models.ImageField(upload_to='logos/', blank=True, null=True)
    price_band = models.CharField(max_length=100)
    open_date = models.DateField()
    close_date = models.DateField()
    issue_size = models.CharField(max_length=100)
    issue_type = models.CharField(max_length=100)
    listing_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    ipo_price = models.FloatField(null=True, blank=True)
    listing_price = models.FloatField(null=True, blank=True)
    current_market_price = models.FloatField(null=True, blank=True)
    rhp_pdf = models.FileField(upload_to='docs/', null=True, blank=True)
    drhp_pdf = models.FileField(upload_to='docs/', null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    @property
    def listing_gain(self):
        if self.ipo_price and self.listing_price:
            return round(((self.listing_price - self.ipo_price) / self.ipo_price) * 100, 2)
        return None
    
    @property
    def current_return(self):
        if self.ipo_price and self.current_market_price:
            return round(((self.current_market_price - self.ipo_price) / self.ipo_price) * 100, 2)
        return None
    
    def __str__(self):
        return self.company_name
    
    class Meta:
        ordering = ['-open_date']
        verbose_name = "IPO"
        verbose_name_plural = "IPOs"


class Broker(models.Model):
    name = models.CharField(max_length=255)
    logo = models.ImageField(upload_to='broker_logos/', blank=True, null=True)
    description = models.TextField(blank=True)
    
    # Ratings
    google_rating = models.FloatField(default=0)
    playstore_rating = models.FloatField(default=0)
    
    # Charges
    account_opening_charge = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    account_maintenance_charge = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    equity_delivery_brokerage = models.CharField(max_length=100, default="0")
    equity_intraday_brokerage = models.CharField(max_length=100, default="0")
    equity_futures_brokerage = models.CharField(max_length=100, default="0")
    equity_options_brokerage = models.CharField(max_length=100, default="0")
    
    # Features (Boolean)
    has_equity = models.BooleanField(default=True)
    has_commodity = models.BooleanField(default=False)
    has_currency = models.BooleanField(default=False)
    has_futures = models.BooleanField(default=False)
    has_options = models.BooleanField(default=False)
    has_mutual_funds = models.BooleanField(default=False)
    has_ipo = models.BooleanField(default=True)
    
    # Additional Info
    trading_platforms = models.TextField(blank=True, help_text="Comma separated platforms")
    customer_support = models.CharField(max_length=255, blank=True)
    website = models.URLField(blank=True)
    
    # Active Clients & Market Share
    active_clients = models.IntegerField(default=0)
    
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['-active_clients']
        verbose_name = "Broker"
        verbose_name_plural = "Brokers"


class SharkInvestor(models.Model):
    name = models.CharField(max_length=255)
    photo = models.ImageField(upload_to='shark_photos/', blank=True, null=True)
    title = models.CharField(max_length=255, blank=True)
    company = models.CharField(max_length=255, blank=True)
    net_worth = models.CharField(max_length=100, blank=True)
    bio = models.TextField(blank=True)
    
    # Social Links
    linkedin = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    website = models.URLField(blank=True)
    
    # Investment Stats
    total_investments = models.IntegerField(default=0)
    total_deals = models.IntegerField(default=0)
    
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']
        verbose_name = "Shark Investor"
        verbose_name_plural = "Shark Investors"