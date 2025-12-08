# apps/store/serializers.py
from rest_framework import serializers
from .models import Store
from apps.users.serializers import UserSerializer


class StoreSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)

    class Meta:
        model = Store
        fields = ['id', 'name', 'address', 'phone', 'owner', 'created_at', 'updated_at']
        read_only_fields = ['id', 'owner', 'created_at', 'updated_at']