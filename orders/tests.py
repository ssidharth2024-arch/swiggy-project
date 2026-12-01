from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from decimal import Decimal
from restaurants.models import Restaurant, FoodItem
from orders.models import Order, OrderItem


class OrderViewsTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.restaurant = Restaurant.objects.create(
            name='Spicy Delight',
            cuisine='North Indian',
            image='https://example.com/rest.jpg',
            rating=Decimal('4.2'),
            address='Connaught Place, New Delhi',
            is_active=True
        )
        self.item = FoodItem.objects.create(
            restaurant=self.restaurant,
            name='Paneer Butter Masala',
            price=Decimal('220.00'),
            image='https://example.com/pbm.jpg',
            is_veg=True,
            is_available=True
        )

    def test_cart_empty_state(self):
        response = self.client.get(reverse('orders:cart_detail'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Your cart is empty')

    def test_cart_add_and_view(self):
        # Add item to cart
        response = self.client.post(reverse('orders:cart_add', kwargs={'item_id': self.item.id}), follow=True)
        self.assertEqual(response.status_code, 200)

        # Check cart page
        cart_response = self.client.get(reverse('orders:cart_detail'))
        self.assertContains(cart_response, self.item.name)
        self.assertContains(cart_response, '₹220')

    def test_cart_ajax_add(self):
        response = self.client.post(
            reverse('orders:cart_add', kwargs={'item_id': self.item.id}),
            HTTP_X_REQUESTED_WITH='XMLHttpRequest'
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data['success'])
        self.assertEqual(data['cart_total_items'], 1)

    def test_checkout_and_order_creation(self):
        # Add item first
        self.client.post(reverse('orders:cart_add', kwargs={'item_id': self.item.id}))

        checkout_data = {
            'customer_name': 'Aman Gupta',
            'phone': '9876543210',
            'delivery_address': 'Flat 101, Green Tower, Karol Bagh',
            'city': 'New Delhi',
            'postal_code': '110005',
            'order_notes': 'Handle with care',
            'payment_method': 'COD'
        }
        response = self.client.post(reverse('orders:checkout'), checkout_data, follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'orders/order_confirmation.html')

        # Check Order in DB
        order = Order.objects.filter(phone='9876543210').first()
        self.assertIsNotNone(order)
        self.assertEqual(order.customer_name, 'Aman Gupta')
        self.assertEqual(order.items.count(), 1)
        self.assertEqual(order.items.first().food_item, self.item)

    def test_order_history_page(self):
        response = self.client.get(reverse('orders:order_history'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'orders/order_history.html')
