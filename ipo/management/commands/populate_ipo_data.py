# ipo/management/commands/populate_ipo_data.py

from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from ipo.models import IPO

class Command(BaseCommand):
    help = 'Populate database with dummy IPO data'

    def handle(self, *args, **kwargs):
        # Clear existing data
        IPO.objects.all().delete()
        self.stdout.write(self.style.WARNING('Cleared existing IPO data'))

        dummy_ipos = [
            # Upcoming IPOs
            {
                'company_name': 'TechVision India Ltd',
                'price_band': '₹250 - ₹280',
                'open_date': timezone.now().date() + timedelta(days=5),
                'close_date': timezone.now().date() + timedelta(days=8),
                'issue_size': '₹1,200 Cr',
                'issue_type': 'Book Built Issue',
                'status': 'upcoming',
            },
            {
                'company_name': 'GreenPower Energy Solutions',
                'price_band': '₹180 - ₹200',
                'open_date': timezone.now().date() + timedelta(days=7),
                'close_date': timezone.now().date() + timedelta(days=10),
                'issue_size': '₹850 Cr',
                'issue_type': 'Book Built Issue',
                'status': 'upcoming',
            },
            {
                'company_name': 'SmartLogistics Pvt Ltd',
                'price_band': '₹120 - ₹140',
                'open_date': timezone.now().date() + timedelta(days=10),
                'close_date': timezone.now().date() + timedelta(days=13),
                'issue_size': '₹600 Cr',
                'issue_type': 'Book Built Issue',
                'status': 'upcoming',
            },
            {
                'company_name': 'HealthCare Plus Technologies',
                'price_band': '₹300 - ₹350',
                'open_date': timezone.now().date() + timedelta(days=12),
                'close_date': timezone.now().date() + timedelta(days=15),
                'issue_size': '₹2,000 Cr',
                'issue_type': 'Book Built Issue',
                'status': 'upcoming',
            },
            
            # Ongoing IPOs
            {
                'company_name': 'FinServe Technologies',
                'price_band': '₹400 - ₹450',
                'open_date': timezone.now().date() - timedelta(days=2),
                'close_date': timezone.now().date() + timedelta(days=1),
                'issue_size': '₹1,500 Cr',
                'issue_type': 'Book Built Issue',
                'status': 'ongoing',
            },
            {
                'company_name': 'CloudNet Systems',
                'price_band': '₹220 - ₹250',
                'open_date': timezone.now().date() - timedelta(days=1),
                'close_date': timezone.now().date() + timedelta(days=2),
                'issue_size': '₹900 Cr',
                'issue_type': 'Book Built Issue',
                'status': 'ongoing',
            },
            {
                'company_name': 'AutoParts Manufacturing',
                'price_band': '₹150 - ₹170',
                'open_date': timezone.now().date(),
                'close_date': timezone.now().date() + timedelta(days=3),
                'issue_size': '₹700 Cr',
                'issue_type': 'Book Built Issue',
                'status': 'ongoing',
            },
            
            # Listed IPOs with gains
            {
                'company_name': 'DataCorp Analytics',
                'price_band': '₹200 - ₹220',
                'open_date': timezone.now().date() - timedelta(days=45),
                'close_date': timezone.now().date() - timedelta(days=42),
                'listing_date': timezone.now().date() - timedelta(days=35),
                'issue_size': '₹1,000 Cr',
                'issue_type': 'Book Built Issue',
                'status': 'listed',
                'ipo_price': 220.0,
                'listing_price': 290.0,
                'current_market_price': 385.0,
            },
            {
                'company_name': 'MegaRetail Chain',
                'price_band': '₹180 - ₹200',
                'open_date': timezone.now().date() - timedelta(days=60),
                'close_date': timezone.now().date() - timedelta(days=57),
                'listing_date': timezone.now().date() - timedelta(days=50),
                'issue_size': '₹1,800 Cr',
                'issue_type': 'Book Built Issue',
                'status': 'listed',
                'ipo_price': 200.0,
                'listing_price': 245.0,
                'current_market_price': 312.0,
            },
            {
                'company_name': 'EduTech Learning Platforms',
                'price_band': '₹300 - ₹350',
                'open_date': timezone.now().date() - timedelta(days=30),
                'close_date': timezone.now().date() - timedelta(days=27),
                'listing_date': timezone.now().date() - timedelta(days=20),
                'issue_size': '₹1,200 Cr',
                'issue_type': 'Book Built Issue',
                'status': 'listed',
                'ipo_price': 350.0,
                'listing_price': 420.0,
                'current_market_price': 495.0,
            },
            {
                'company_name': 'PharmaCure Industries',
                'price_band': '₹250 - ₹280',
                'open_date': timezone.now().date() - timedelta(days=90),
                'close_date': timezone.now().date() - timedelta(days=87),
                'listing_date': timezone.now().date() - timedelta(days=80),
                'issue_size': '₹2,500 Cr',
                'issue_type': 'Book Built Issue',
                'status': 'listed',
                'ipo_price': 280.0,
                'listing_price': 310.0,
                'current_market_price': 425.0,
            },
            {
                'company_name': 'RenewSolar Energy',
                'price_band': '₹140 - ₹160',
                'open_date': timezone.now().date() - timedelta(days=75),
                'close_date': timezone.now().date() - timedelta(days=72),
                'listing_date': timezone.now().date() - timedelta(days=65),
                'issue_size': '₹800 Cr',
                'issue_type': 'Book Built Issue',
                'status': 'listed',
                'ipo_price': 160.0,
                'listing_price': 195.0,
                'current_market_price': 248.0,
            },
            {
                'company_name': 'TravelHub Booking Services',
                'price_band': '₹100 - ₹120',
                'open_date': timezone.now().date() - timedelta(days=120),
                'close_date': timezone.now().date() - timedelta(days=117),
                'listing_date': timezone.now().date() - timedelta(days=110),
                'issue_size': '₹650 Cr',
                'issue_type': 'Book Built Issue',
                'status': 'listed',
                'ipo_price': 120.0,
                'listing_price': 98.0,
                'current_market_price': 135.0,
            },
            {
                'company_name': 'AgriTech Solutions',
                'price_band': '₹90 - ₹110',
                'open_date': timezone.now().date() - timedelta(days=50),
                'close_date': timezone.now().date() - timedelta(days=47),
                'listing_date': timezone.now().date() - timedelta(days=40),
                'issue_size': '₹500 Cr',
                'issue_type': 'Book Built Issue',
                'status': 'listed',
                'ipo_price': 110.0,
                'listing_price': 125.0,
                'current_market_price': 168.0,
            },
        ]

        count = 0
        for ipo_data in dummy_ipos:
            IPO.objects.create(**ipo_data)
            count += 1
            self.stdout.write(
                self.style.SUCCESS(f'✓ Created: {ipo_data["company_name"]}')
            )

        self.stdout.write(
            self.style.SUCCESS(f'\n🎉 Successfully populated {count} IPOs!')
        )
        self.stdout.write(
            self.style.SUCCESS(f'   - Upcoming: {len([i for i in dummy_ipos if i["status"] == "upcoming"])}')
        )
        self.stdout.write(
            self.style.SUCCESS(f'   - Ongoing: {len([i for i in dummy_ipos if i["status"] == "ongoing"])}')
        )
        self.stdout.write(
            self.style.SUCCESS(f'   - Listed: {len([i for i in dummy_ipos if i["status"] == "listed"])}')
        )