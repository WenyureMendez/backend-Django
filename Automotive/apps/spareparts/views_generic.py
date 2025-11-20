from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import Spareparts
from .serializers import SparepartSerializer


# Listar y crear repuestos
class SparepartListCreateGenericAPIView(ListCreateAPIView):
    queryset = Spareparts.objects.all()
    serializer_class = SparepartSerializer


# Consultar, actualizar o eliminar un repuesto
class SparepartRetrieveUpdateDestroyGenericAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Spareparts.objects.all()
    serializer_class = SparepartSerializer
