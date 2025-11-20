from rest_framework.routers import DefaultRouter
from .views_viewset import MechanicViewSet, ServiceViewSet

router = DefaultRouter()
router.register(r'mechanics', MechanicViewSet)
router.register(r'services', ServiceViewSet)

urlpatterns = router.urls
