from rest_framework import viewsets
from .models import Spareparts
from .serializers import SparepartSerializer

class SparepartViewSet(viewsets.ModelViewSet):
    queryset = Spareparts.objects.all()
    serializer_class = SparepartSerializer
