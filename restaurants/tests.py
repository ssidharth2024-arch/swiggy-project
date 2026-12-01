from django.test import TestCase, Client
from django.urls import reverse
from .models import Restaurant, Category, FoodItem, ContactMessage
from decimal import Decimal


class RestaurantViewsTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.category = Category.objects.create(
            name='Biryani',
            image='https://example.com/cat.jpg',
            description='Test category'
        )
        self.restaurant = Restaurant.objects.create(
            name='Test Biryani House',
            cuisine='Biryani',
            image='https://example.com/rest.jpg',
            rating=Decimal('4.5'),
            delivery_time='25-30 mins',
            minimum_order=Decimal('100.00'),
            cost_for_two=Decimal('350.00'),
            address='123 Test Street, New Delhi',
            is_active=True
        )
        self.food_item = FoodItem.objects.create(
            restaurant=self.restaurant,
            category=self.category,
            name='Test Dum Biryani',
            description='Delicious dum biryani with spices',
            price=Decimal('250.00'),
            image='https://example.com/food.jpg',
            is_veg=False,
            is_available=True,
            is_featured=True
        )

    def test_home_page_status_code(self):
        response = self.client.get(reverse('restaurants:home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'restaurants/home.html')
        self.assertContains(response, 'Order Food Online')
        self.assertContains(response, self.restaurant.name)

    def test_restaurant_listing_page(self):
        response = self.client.get(reverse('restaurants:restaurant_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.restaurant.name)

    def test_restaurant_listing_search(self):
        response = self.client.get(reverse('restaurants:restaurant_list'), {'q': 'Dum Biryani'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.restaurant.name)

    def test_restaurant_listing_cuisine_filter(self):
        response = self.client.get(reverse('restaurants:restaurant_list'), {'cuisine': 'Biryani'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.restaurant.name)

    def test_restaurant_detail_page(self):
        response = self.client.get(reverse('restaurants:restaurant_detail', kwargs={'slug': self.restaurant.slug}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.restaurant.name)
        self.assertContains(response, self.food_item.name)

    def test_about_page(self):
        response = self.client.get(reverse('restaurants:about'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'About the BiteBox Platform')

    def test_contact_form_submission(self):
        post_data = {
            'name': 'Ramesh Kumar',
            'email': 'ramesh@example.com',
            'phone': '9876543210',
            'subject': 'Food Quality Feedback',
            'message': 'Everything was delicious and delivered on time.'
        }
        response = self.client.post(reverse('restaurants:contact'), post_data, follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertTrue(ContactMessage.objects.filter(email='ramesh@example.com').exists())
