from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status

from suppliers.models import Contact, Product, Supplier


class ContactModelTests(TestCase):
    def setUp(self):
        self.factory_contact = Contact.objects.create(
            email="test@mail.ru",
            country="Россия",
            city="Краснодар",
            street="Гагарина",
            house_number="10"
        )

        self.product = Product.objects.create(
            name="Смартфон",
            model="Xiaomi",
            release_date="2025-12-11"
        )

        self.factory = Supplier.objects.create(
            name="Завод Електро",
            type="factory",
            contact=self.factory_contact
        )
        self.factory.products.add(self.product)

    def test_supplier_level(self):
        retail_contact = Contact.objects.create(
            email="retail@mail.ru",
            country="Россия",
            city="Москва",
            street="Арбат",
            house_number="10"
        )

        retail = Supplier.objects.create(
            name="Розничная сеть",
            contact=retail_contact,
            supplier=self.factory
        )

        self.assertEqual(retail.level, 1)

        sole_trader_contact = Contact.objects.create(
            email="ip@mail.ru",
            country="Россия",
            city="Питер",
            street="Невский",
            house_number="15"
        )

        sole_trader = Supplier.objects.create(
            name="ИП Иванов",
            contact=sole_trader_contact,
            supplier=retail
        )

        self.assertEqual(sole_trader.level, 2)

    def test_debt_field_works(self):
        contact = Contact.objects.create(
            email="debt@mail.ru",
            country="Россия",
            city="Москва",
            street="Ценр",
            house_number="100"
        )

        supplier = Supplier.objects.create(
            name="Должник",
            contact=contact,
            debt=100500.50
        )
        self.assertEqual(supplier.debt, 100500.50)


class APITest(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="test",
            password="testpass",
            is_active=True,
        )

        self.contact = Contact.objects.create(
            email="API@mail.ru",
            country="Россия",
            city="Ростов",
            street="набережная",
            house_number="1"
        )

        self.supplier = Supplier.objects.create(
            name="Поставщик",
            contact=self.contact,
            debt=500
        )

        self.client.force_authenticate(user=self.user)

    def test_crud_operations(self):
        # GET
        response = self.client.get('/api/suppliers/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # POST
        post_contact = Contact.objects.create(
            email="new_supplier@mail.ru",
            country="Россия",
            city="Новосибирск",
            street="Новая",
            house_number="50"
        )

        data = {
            "name": "Новый поставщик",
            "type": "factory",
            "contact": post_contact.id,
            "products": [],
            "supplier": None,
            "debt": "100.00"
        }
        response = self.client.post('/api/suppliers/', data, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        # PATCH
        new_id = response.data['id']
        response = self.client.patch(f'/api/suppliers/{new_id}/', {"name": "Обновлено"})

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        # DELETE
        response = self.client.delete(f'/api/suppliers/{new_id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_debt_operations(self):
        url = f'/api/suppliers/{self.supplier.id}/'

        # Пытаемся изменить долг
        response = self.client.patch(url, {'debt': '0'}, format='json')

        # Проверяем что не поменялся долг
        self.supplier.refresh_from_db()
        self.assertEqual(self.supplier.debt, 500)

    def test_country_filter(self):
        response = self.client.get('/api/suppliers/?country=Россия')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_inactive_user(self):
        inactive_user = User.objects.create_user(
            username="inactive",
            password="123",
            is_active=False,
        )

        self.client.force_authenticate(user=inactive_user)
        response = self.client.get('/api/suppliers/')
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
