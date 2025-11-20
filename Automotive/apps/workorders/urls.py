from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import WorkOrderViewSet, WorkorderServiceViewSet, WorkorderSparepartViewSet, home

router = DefaultRouter()
router.register(r'workorders', WorkOrderViewSet)
router.register(r'workorders-services', WorkorderServiceViewSet)
router.register(r'workorders-spareparts', WorkorderSparepartViewSet)

urlpatterns = [
    path('inicio/', home, name='home_workorders'),
    path('api/', include(router.urls)),  # todos los endpoints REST
]
