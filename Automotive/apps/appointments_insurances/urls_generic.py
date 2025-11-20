from django.urls import path
from .views_generic import (
    AppointmentListCreateGenericAPIView,
    AppointmentRetrieveUpdateDestroyGenericAPIView,
    InsuranceListCreateGenericAPIView,
    InsuranceRetrieveUpdateDestroyGenericAPIView
)

urlpatterns = [
    # Rutas para citas
    path('appointments/', AppointmentListCreateGenericAPIView.as_view(), name='appointment-list-create'),
    path('appointments/<int:pk>/', AppointmentRetrieveUpdateDestroyGenericAPIView.as_view(), name='appointment-detail'),

    # Rutas para seguros
    path('insurances/', InsuranceListCreateGenericAPIView.as_view(), name='insurance-list-create'),
    path('insurances/<int:pk>/', InsuranceRetrieveUpdateDestroyGenericAPIView.as_view(), name='insurance-detail'),
]
