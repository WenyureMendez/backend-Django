from django.urls import path
from .views_generic import (
    MechanicListCreateGenericAPIView,
    MechanicRetrieveUpdateDestroyGenericAPIView,
    ServiceListCreateGenericAPIView,
    ServiceRetrieveUpdateDestroyGenericAPIView
)

urlpatterns = [
    # Rutas para mecánicos
    path('mechanics/', MechanicListCreateGenericAPIView.as_view(), name='mechanic-list-create'),
    path('mechanics/<int:pk>/', MechanicRetrieveUpdateDestroyGenericAPIView.as_view(), name='mechanic-detail'),

    # Rutas para servicios
    path('services/', ServiceListCreateGenericAPIView.as_view(), name='service-list-create'),
    path('services/<int:pk>/', ServiceRetrieveUpdateDestroyGenericAPIView.as_view(), name='service-detail'),
]
