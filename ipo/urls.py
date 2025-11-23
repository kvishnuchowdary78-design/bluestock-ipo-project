# ipo/urls.py

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    IPOViewSet, BrokerViewSet, SharkInvestorViewSet,
    ipo_list_view, index_view, brokers_view, sharks_view
)

router = DefaultRouter()
router.register(r'ipo', IPOViewSet, basename='ipo')
router.register(r'brokers', BrokerViewSet, basename='broker')
router.register(r'sharks', SharkInvestorViewSet, basename='shark')

urlpatterns = [
    path('', include(router.urls)),
    path('frontend/', ipo_list_view, name='frontend'),
    path('home/', index_view, name='home'),
    path('brokers-page/', brokers_view, name='brokers-page'),
    path('sharks-page/', sharks_view, name='sharks-page'),
]