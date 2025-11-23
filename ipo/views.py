# ipo/views.py

from django.shortcuts import render
from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import IPO, Broker, SharkInvestor
from .serializers import (
    IPOSerializer, BrokerSerializer, 
    BrokerListSerializer, SharkInvestorSerializer
)


class IPOViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = IPO.objects.all()
    serializer_class = IPOSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['company_name', 'issue_type']
    ordering_fields = ['open_date', 'company_name']
    
    @action(detail=False, methods=['get'])
    def upcoming(self, request):
        upcoming_ipos = self.queryset.filter(status='upcoming')
        serializer = self.get_serializer(upcoming_ipos, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def ongoing(self, request):
        ongoing_ipos = self.queryset.filter(status='ongoing')
        serializer = self.get_serializer(ongoing_ipos, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def listed(self, request):
        listed_ipos = self.queryset.filter(status='listed')
        serializer = self.get_serializer(listed_ipos, many=True)
        return Response(serializer.data)


class BrokerViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Broker.objects.filter(is_active=True)
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['name', 'google_rating', 'active_clients']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return BrokerListSerializer
        return BrokerSerializer
    
    @action(detail=False, methods=['get'])
    def top_rated(self, request):
        top_brokers = self.queryset.order_by('-google_rating')[:10]
        serializer = BrokerListSerializer(top_brokers, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def by_clients(self, request):
        brokers = self.queryset.order_by('-active_clients')
        serializer = BrokerListSerializer(brokers, many=True)
        return Response(serializer.data)


class SharkInvestorViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SharkInvestor.objects.filter(is_active=True)
    serializer_class = SharkInvestorSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'company']


# Template Views
def ipo_list_view(request):
    return render(request, 'ipo_list.html')

def index_view(request):
    return render(request, 'index.html')

def brokers_view(request):
    return render(request, 'brokers.html')

def sharks_view(request):
    return render(request, 'sharks.html')