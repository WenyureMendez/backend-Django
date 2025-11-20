from rest_framework import serializers
from .models import Spareparts

class SparepartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Spareparts
        fields = '__all__'
