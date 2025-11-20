from django.urls import path
from .views_generic import (
    WorkOrderListCreateGenericAPIView,
    WorkOrderRetrieveUpdateDestroyGenericAPIView
)

urlpatterns = [
    # Rutas para órdenes de trabajo
    path('workorders/', WorkOrderListCreateGenericAPIView.as_view(), name='workorder-list-create'),
    path('workorders/<int:pk>/', WorkOrderRetrieveUpdateDestroyGenericAPIView.as_view(), name='workorder-detail'),
]
