from rest_framework.routers import DefaultRouter
from .views_viewset import (
    WorkOrderViewSet,
    WorkorderServiceViewSet,
    WorkorderSparepartViewSet
)

router = DefaultRouter()
router.register(r'workorders', WorkOrderViewSet)
router.register(r'workorderservices', WorkorderServiceViewSet)
router.register(r'workorderspareparts', WorkorderSparepartViewSet)

urlpatterns = router.urls

