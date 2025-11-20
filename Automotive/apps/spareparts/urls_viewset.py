from rest_framework.routers import DefaultRouter
from .views_viewset import SparepartViewSet

router = DefaultRouter()
router.register(r'spareparts', SparepartViewSet)

urlpatterns = router.urls
