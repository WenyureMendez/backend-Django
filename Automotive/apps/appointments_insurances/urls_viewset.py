from rest_framework.routers import DefaultRouter
from .views_viewset import AppointmentViewSet, InsuranceViewSet

router = DefaultRouter()
router.register(r'appointments', AppointmentViewSet)
router.register(r'insurances', InsuranceViewSet)

urlpatterns = router.urls
