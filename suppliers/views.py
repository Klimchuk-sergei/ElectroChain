from rest_framework import viewsets, permissions
from .models import Supplier, Product, Contact
from .serializers import SupplierSerializer, ContactSerializer, ProductSerializer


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
    serializer_class = SupplierSerializer
    permission_classes = [IsActiveEmployee]

    queryset = Supplier.objects.all()

    def get_queryset(self):
        queryset = Supplier.objects.all()

        country = self.request.query_params.get('country')

        if country:
            queryset = queryset.filter(contact__country__icontains=country)

        return queryset
