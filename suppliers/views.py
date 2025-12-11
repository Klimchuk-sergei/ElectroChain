from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Supplier, Product, Contact
from .serializers import SupplierSerializer, ContactSerializer, ProductSerializer
from .filters import SupplierFilter


class IsActiveEmployee(permissions.BasePermission):
    """Проверка на активного пользователя"""
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False

        return request.user.is_active


class ContactViewSet(viewsets.ModelViewSet):
    """СКГВ контактов"""
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer
    permission_classes = [IsActiveEmployee]


class ProductViewSet(viewsets.ModelViewSet):
    """CRUD продуктов"""
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsActiveEmployee]


class SupplierViewSet(viewsets.ModelViewSet):
    """CRUD поставщиков"""
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer
    permission_classes = [IsActiveEmployee]
