import django_filters
from .models import Supplier


class SupplierFilter(django_filters.FilterSet):
    country = django_filters.CharFilter(field_name='contact_country', lookup_expr='icontains', label='страна')

    class Meta:
        model = Supplier
        fields = ['type', 'level', 'country']
