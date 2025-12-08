# apps/store/views.py
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Store
from .serializers import StoreSerializer
from apps.store.permissions import IsOwner


class StoreViewSet(viewsets.ModelViewSet):
    queryset = Store.objects.all()
    serializer_class = StoreSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.role == 'owner':
            return Store.objects.filter(owner=self.request.user)
        return Store.objects.filter(id=self.request.user.store.id)

    def perform_create(self, serializer):
        if self.request.user.role != 'owner':
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("Only owners can create stores")
        serializer.save(owner=self.request.user)

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsOwner()]
        return super().get_permissions()