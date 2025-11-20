from rest_framework.routers import DefaultRouter
from .views_viewset import CustomerViewSet, VehicleViewSet

router = DefaultRouter()
router.register(r'customers', CustomerViewSet)
router.register(r'vehicles', VehicleViewSet)

urlpatterns = router.urls
