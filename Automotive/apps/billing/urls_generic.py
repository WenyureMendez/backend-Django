from django.urls import path
from .views_generic import (
    InvoiceListCreateGenericAPIView,
    InvoiceRetrieveUpdateDestroyGenericAPIView,
    PaymentListCreateGenericAPIView,
    PaymentRetrieveUpdateDestroyGenericAPIView
)

urlpatterns = [
    path('invoices/', InvoiceListCreateGenericAPIView.as_view()),
    path('invoices/<int:pk>/', InvoiceRetrieveUpdateDestroyGenericAPIView.as_view()),
    path('payments/', PaymentListCreateGenericAPIView.as_view()),
    path('payments/<int:pk>/', PaymentRetrieveUpdateDestroyGenericAPIView.as_view()),
]

