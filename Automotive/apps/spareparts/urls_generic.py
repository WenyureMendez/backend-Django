from django.urls import path
from .views_generic import (
    SparepartListCreateGenericAPIView,
    SparepartRetrieveUpdateDestroyGenericAPIView
)

urlpatterns = [
    # Rutas para repuestos
    path('spareparts/', SparepartListCreateGenericAPIView.as_view(), name='sparepart-list-create'),
    path('spareparts/<int:pk>/', SparepartRetrieveUpdateDestroyGenericAPIView.as_view(), name='sparepart-detail'),
]
