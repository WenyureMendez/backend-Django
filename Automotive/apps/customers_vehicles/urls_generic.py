from django.urls import path
from .views_generic import (
    CustomerListCreateGenericAPIView,
    CustomerRetrieveUpdateDestroyGenericAPIView,
    VehicleListCreateGenericAPIView,
    VehicleRetrieveUpdateDestroyGenericAPIView
)

urlpatterns = [
    # Rutas para clientes
    path('customers/', CustomerListCreateGenericAPIView.as_view(), name='customer-list-create'),
    path('customers/<int:pk>/', CustomerRetrieveUpdateDestroyGenericAPIView.as_view(), name='customer-detail'),

    # Rutas para vehículos
    path('vehicles/', VehicleListCreateGenericAPIView.as_view(), name='vehicle-list-create'),
    path('vehicles/<int:pk>/', VehicleRetrieveUpdateDestroyGenericAPIView.as_view(), name='vehicle-detail'),
]
