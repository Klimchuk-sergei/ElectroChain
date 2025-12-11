from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SupplierViewSet, ContactViewSet, ProductViewSet

router = DefaultRouter()
router.register(r'suppliers', SupplierViewSet)
router.register(r'contacts', ContactViewSet)
router.register(r'products', ProductViewSet)

urlpatterns = [
    path('', include(router.urls)),
]