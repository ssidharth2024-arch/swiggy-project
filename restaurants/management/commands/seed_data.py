from decimal import Decimal
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from accounts.models import UserProfile
from restaurants.models import Category, Restaurant, FoodItem, ContactMessage
from orders.models import Order, OrderItem


class Command(BaseCommand):
    help = "Seeds database with initial categories, restaurants, food items, demo users, and sample orders."

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Starting database seeding for BiteBox..."))

        # 1. Create Superuser (admin / admin123)
        if not User.objects.filter(username='admin').exists():
            admin_user = User.objects.create_superuser(
                username='admin',
                email='admin@bitebox.local',
                password='admin123',
                first_name='System',
                last_name='Administrator'
            )
            self.stdout.write(self.style.SUCCESS("Created Superuser: admin (password: admin123)"))
        else:
            admin_user = User.objects.get(username='admin')
            admin_user.set_password('admin123')
            admin_user.save()

        # 2. Create Demo Student User (student / student123)
        if not User.objects.filter(username='student').exists():
            student_user = User.objects.create_user(
                username='student',
                email='student@bitebox.local',
                password='student123',
                first_name='Yash',
                last_name='Malik'
            )
            profile, _ = UserProfile.objects.get_or_create(user=student_user)
            profile.phone = '9876543210'
            profile.address = 'Flat 402, Sunshine Residency, Connaught Place'
            profile.city = 'New Delhi'
            profile.pincode = '110001'
            profile.save()
            self.stdout.write(self.style.SUCCESS("Created Demo User: student (password: student123)"))
        else:
            student_user = User.objects.get(username='student')

        # 3. Create Categories
        categories_data = [
            {
                'name': 'Biryani',
                'image': 'https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?auto=format&fit=crop&w=400&q=80',
                'description': 'Aromatic rice preparations cooked with fragrant Indian spices and tender meat or veggies.',
                'order': 1
            },
            {
                'name': 'North Indian',
                'image': 'https://images.unsplash.com/photo-1585937421612-70a008356fbe?auto=format&fit=crop&w=400&q=80',
                'description': 'Rich curries, buttery gravies, and tandoori naans from the heart of Punjab and Delhi.',
                'order': 2
            },
            {
                'name': 'South Indian',
                'image': 'https://images.unsplash.com/photo-1610192244261-3f33de3f55e4?auto=format&fit=crop&w=400&q=80',
                'description': 'Crispy dosas, fluffy idlis, and hot sambar bursting with authentic coastal flavors.',
                'order': 3
            },
            {
                'name': 'Italian & Pizza',
                'image': 'https://images.unsplash.com/photo-1513104890138-7c749659a591?auto=format&fit=crop&w=400&q=80',
                'description': 'Wood-fired pizzas with stringy mozzarella cheese and handmade artisanal pastas.',
                'order': 4
            },
            {
                'name': 'Fast Food & Burgers',
                'image': 'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&w=400&q=80',
                'description': 'Juicy grilled burgers, crispy fries, wraps, and savory finger foods.',
                'order': 5
            },
            {
                'name': 'Chinese',
                'image': 'https://images.unsplash.com/photo-1569718212165-3a8278d5f624?auto=format&fit=crop&w=400&q=80',
                'description': 'Hakka noodles, Manchurian, fried rice, and dim sums loaded with umami goodness.',
                'order': 6
            },
            {
                'name': 'Desserts & Bakery',
                'image': 'https://images.unsplash.com/photo-1551024709-8f23befc6f87?auto=format&fit=crop&w=400&q=80',
                'description': 'Mouthwatering pastries, traditional gulab jamun, waffles, and decadent sweets.',
                'order': 7
            },
            {
                'name': 'Healthy & Salads',
                'image': 'https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=400&q=80',
                'description': 'Nutrient-rich bowls, organic greens, protein salads, and fresh smoothies.',
                'order': 8
            },
        ]

        cat_objs = {}
        for c in categories_data:
            cat, _ = Category.objects.get_or_create(
                name=c['name'],
                defaults={
                    'image': c['image'],
                    'description': c['description'],
                    'display_order': c['order']
                }
            )
            cat_objs[c['name']] = cat

        # 4. Create Restaurants and FoodItems
        restaurants_data = [
            {
                'name': 'Bawarchi Biryani Mahal',
                'cuisine': 'Biryani',
                'image': 'https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?auto=format&fit=crop&w=800&q=80',
                'rating': Decimal('4.6'),
                'rating_count': 420,
                'delivery_time': '25-30 mins',
                'minimum_order': Decimal('149.00'),
                'cost_for_two': Decimal('450.00'),
                'address': 'Radial Road 3, Inner Circle, Connaught Place, New Delhi',
                'is_pure_veg': False,
                'is_featured': True,
                'description': 'Legendary Hyderabadi Dum Biryanis and slow-cooked kebabs prepared using authentic royal recipes.',
                'items': [
                    {
                        'name': 'Hyderabadi Chicken Dum Biryani',
                        'price': Decimal('299.00'),
                        'is_veg': False,
                        'is_featured': True,
                        'category': 'Biryani',
                        'image': 'https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.8'),
                        'description': 'Slow-cooked fragrant basmati rice layered with marinated chicken, saffron, and fried onions. Served with mirchi ka salan and burani raita.'
                    },
                    {
                        'name': 'Royal Shahi Paneer Biryani',
                        'price': Decimal('259.00'),
                        'is_veg': True,
                        'is_featured': True,
                        'category': 'Biryani',
                        'image': 'https://images.unsplash.com/photo-1642821373181-696a54913e9a?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.5'),
                        'description': 'Tender cubes of malai paneer layered with aromatic spices and saffron long-grain rice.'
                    },
                    {
                        'name': 'Mutton Galouti Kebab (4 Pcs)',
                        'price': Decimal('349.00'),
                        'is_veg': False,
                        'is_featured': False,
                        'category': 'Biryani',
                        'image': 'https://images.unsplash.com/photo-1599488615731-7e5c2823ff28?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.7'),
                        'description': 'Melt-in-mouth minced mutton patties infused with 24 secret Awadhi spices.'
                    },
                    {
                        'name': 'Shahi Tukda with Rabdi',
                        'price': Decimal('139.00'),
                        'is_veg': True,
                        'is_featured': False,
                        'category': 'Desserts & Bakery',
                        'image': 'https://images.unsplash.com/photo-1551024709-8f23befc6f87?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.6'),
                        'description': 'Crispy ghee-fried bread dipped in sugar syrup and topped with rich cardamom rabdi and pistachios.'
                    }
                ]
            },
            {
                'name': 'Punjabi Angithi',
                'cuisine': 'North Indian',
                'image': 'https://images.unsplash.com/photo-1585937421612-70a008356fbe?auto=format&fit=crop&w=800&q=80',
                'rating': Decimal('4.5'),
                'rating_count': 680,
                'delivery_time': '30-35 mins',
                'minimum_order': Decimal('120.00'),
                'cost_for_two': Decimal('400.00'),
                'address': 'Main Market, Karol Bagh, New Delhi',
                'is_pure_veg': False,
                'is_featured': True,
                'description': 'Home-style Punjabi curries, buttery dal makhani, and tandoor fresh breads.',
                'items': [
                    {
                        'name': 'Dal Makhani Special',
                        'price': Decimal('229.00'),
                        'is_veg': True,
                        'is_featured': True,
                        'category': 'North Indian',
                        'image': 'https://images.unsplash.com/photo-1546833999-b9f581a1996d?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.9'),
                        'description': 'Black lentils simmered overnight on charcoal fire, finished with churned white butter and fresh cream.'
                    },
                    {
                        'name': 'Butter Chicken Boneless',
                        'price': Decimal('329.00'),
                        'is_veg': False,
                        'is_featured': True,
                        'category': 'North Indian',
                        'image': 'https://images.unsplash.com/photo-1603894584373-5ac82b2ae398?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.8'),
                        'description': 'Tandoori chicken tikka cooked in velvety tomato, butter, and cashew nut gravy.'
                    },
                    {
                        'name': 'Paneer Tikka Masala',
                        'price': Decimal('269.00'),
                        'is_veg': True,
                        'is_featured': False,
                        'category': 'North Indian',
                        'image': 'https://images.unsplash.com/photo-1567184109191-37a6c9d968ec?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.5'),
                        'description': 'Smoky roasted paneer cubes tossed in onion tomato masala gravy.'
                    },
                    {
                        'name': 'Butter Garlic Naan',
                        'price': Decimal('55.00'),
                        'is_veg': True,
                        'is_featured': False,
                        'category': 'North Indian',
                        'image': 'https://images.unsplash.com/photo-1601050690597-df0568f70950?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.7'),
                        'description': 'Fluffy tandoori refined flour bread glazed with melted butter and fresh roasted minced garlic.'
                    }
                ]
            },
            {
                'name': 'Sagar Ratna Heritage',
                'cuisine': 'South Indian',
                'image': 'https://images.unsplash.com/photo-1610192244261-3f33de3f55e4?auto=format&fit=crop&w=800&q=80',
                'rating': Decimal('4.7'),
                'rating_count': 940,
                'delivery_time': '20-25 mins',
                'minimum_order': Decimal('99.00'),
                'cost_for_two': Decimal('300.00'),
                'address': 'Lodhi Colony Institutional Area, New Delhi',
                'is_pure_veg': True,
                'is_featured': True,
                'description': 'Award-winning vegetarian South Indian classics served with 4 fresh chutneys and hot piping sambar.',
                'items': [
                    {
                        'name': 'Mysore Masala Dosa',
                        'price': Decimal('169.00'),
                        'is_veg': True,
                        'is_featured': True,
                        'category': 'South Indian',
                        'image': 'https://images.unsplash.com/photo-1610192244261-3f33de3f55e4?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.8'),
                        'description': 'Crispy golden crepe smeared with spicy red chili garlic chutney and stuffed with spiced potato mash.'
                    },
                    {
                        'name': 'Steamed Idli & Vada Combo',
                        'price': Decimal('129.00'),
                        'is_veg': True,
                        'is_featured': False,
                        'category': 'South Indian',
                        'image': 'https://images.unsplash.com/photo-1589301760014-d929f3979dbc?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.6'),
                        'description': 'Two fluffy steamed rice cakes and two crispy golden medu vadas served with coconut and tomato chutneys.'
                    },
                    {
                        'name': 'Rava Onion Dosa',
                        'price': Decimal('179.00'),
                        'is_veg': True,
                        'is_featured': False,
                        'category': 'South Indian',
                        'image': 'https://images.unsplash.com/photo-1589301760014-d929f3979dbc?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.5'),
                        'description': 'Crispy semolina crepe tempered with chopped onions, green chilies, and curry leaves.'
                    },
                    {
                        'name': 'Filter Coffee (Hot Brew)',
                        'price': Decimal('69.00'),
                        'is_veg': True,
                        'is_featured': False,
                        'category': 'South Indian',
                        'image': 'https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.9'),
                        'description': 'Traditional South Indian chicory blend filter coffee frothed to perfection with boiling fresh milk.'
                    }
                ]
            },
            {
                'name': 'La Milano Pizzeria',
                'cuisine': 'Italian & Pizza',
                'image': 'https://images.unsplash.com/photo-1513104890138-7c749659a591?auto=format&fit=crop&w=800&q=80',
                'rating': Decimal('4.3'),
                'rating_count': 510,
                'delivery_time': '30-40 mins',
                'minimum_order': Decimal('199.00'),
                'cost_for_two': Decimal('550.00'),
                'address': 'Club Road, Defence Colony Market, New Delhi',
                'is_pure_veg': False,
                'is_featured': True,
                'description': 'Hand-tossed Italian crust pizzas, creamy pastas, and cheesy garlic breadsticks.',
                'items': [
                    {
                        'name': 'Paneer Tikka Cheesy Pizza',
                        'price': Decimal('349.00'),
                        'is_veg': True,
                        'is_featured': True,
                        'category': 'Italian & Pizza',
                        'image': 'https://images.unsplash.com/photo-1513104890138-7c749659a591?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.6'),
                        'description': 'Tandoori paneer cubes, crisp capsicum, onion, and 100% real dairy mozzarella cheese.'
                    },
                    {
                        'name': 'Barbeque Chicken Supreme Pizza',
                        'price': Decimal('399.00'),
                        'is_veg': False,
                        'is_featured': True,
                        'category': 'Italian & Pizza',
                        'image': 'https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.7'),
                        'description': 'Smoky BBQ chicken chunks, red paprika, jalapenos, and grilled onions over San Marzano tomato sauce.'
                    },
                    {
                        'name': 'Stuffed Cheesy Garlic Bread',
                        'price': Decimal('149.00'),
                        'is_veg': True,
                        'is_featured': False,
                        'category': 'Italian & Pizza',
                        'image': 'https://images.unsplash.com/photo-1619895092538-128341789043?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.5'),
                        'description': 'Freshly baked baguette loaded with liquid cheddar, sweet corn, green chilies, and garlic herb butter.'
                    },
                    {
                        'name': 'Creamy Alfredo Penne Pasta',
                        'price': Decimal('279.00'),
                        'is_veg': True,
                        'is_featured': False,
                        'category': 'Italian & Pizza',
                        'image': 'https://images.unsplash.com/photo-1621996346565-e3d5d628105d?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.4'),
                        'description': 'Penne pasta tossed in velvety garlic parmesan cream sauce with sauteed mushrooms and bell peppers.'
                    }
                ]
            },
            {
                'name': 'The Burger Club',
                'cuisine': 'Fast Food & Burgers',
                'image': 'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&w=800&q=80',
                'rating': Decimal('4.2'),
                'rating_count': 380,
                'delivery_time': '20-30 mins',
                'minimum_order': Decimal('99.00'),
                'cost_for_two': Decimal('320.00'),
                'address': 'Main Ring Road, Rajouri Garden, New Delhi',
                'is_pure_veg': False,
                'is_featured': False,
                'description': 'Gourmet handcrafted burgers, crispy peri peri crinkle fries, and thick milkshakes.',
                'items': [
                    {
                        'name': 'Crispy Veggie Crunch Burger',
                        'price': Decimal('119.00'),
                        'is_veg': True,
                        'is_featured': True,
                        'category': 'Fast Food & Burgers',
                        'image': 'https://images.unsplash.com/photo-1550547660-d9450f859349?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.3'),
                        'description': 'Golden fried mixed vegetable patty, crunchy iceberg lettuce, melted cheese, and creamy thousand island mayo.'
                    },
                    {
                        'name': 'Double Chicken Tower Burger',
                        'price': Decimal('229.00'),
                        'is_veg': False,
                        'is_featured': True,
                        'category': 'Fast Food & Burgers',
                        'image': 'https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.6'),
                        'description': 'Two juicy grilled chicken patties, double cheddar slice, caramelized onions, and smoky chipotle mayo.'
                    },
                    {
                        'name': 'Peri Peri Crinkle Fries',
                        'price': Decimal('99.00'),
                        'is_veg': True,
                        'is_featured': False,
                        'category': 'Fast Food & Burgers',
                        'image': 'https://images.unsplash.com/photo-1576107232684-1279f3908594?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.5'),
                        'description': 'Crispy crinkle-cut golden potatoes tossed in zesty African peri-peri herb seasoning.'
                    }
                ]
            },
            {
                'name': 'Mainland Dragon',
                'cuisine': 'Chinese',
                'image': 'https://images.unsplash.com/photo-1569718212165-3a8278d5f624?auto=format&fit=crop&w=800&q=80',
                'rating': Decimal('4.4'),
                'rating_count': 490,
                'delivery_time': '35-40 mins',
                'minimum_order': Decimal('150.00'),
                'cost_for_two': Decimal('480.00'),
                'address': 'Press Enclave Road, Saket District Centre, New Delhi',
                'is_pure_veg': False,
                'is_featured': False,
                'description': 'Wok-tossed noodles, spicy Indo-Chinese gravies, and steamed dim sums.',
                'items': [
                    {
                        'name': 'Chili Paneer Gravy with Fried Rice',
                        'price': Decimal('249.00'),
                        'is_veg': True,
                        'is_featured': True,
                        'category': 'Chinese',
                        'image': 'https://images.unsplash.com/photo-1569718212165-3a8278d5f624?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.5'),
                        'description': 'Crispy fried paneer cubes tossed in garlic, green chilies, and dark soy sauce paired with vegetable wok fried rice.'
                    },
                    {
                        'name': 'Hakka Chicken Noodles',
                        'price': Decimal('219.00'),
                        'is_veg': False,
                        'is_featured': False,
                        'category': 'Chinese',
                        'image': 'https://images.unsplash.com/photo-1585032226651-759b368d7246?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.4'),
                        'description': 'Stir-fried noodles with shredded chicken, crunchy carrots, cabbage, and aromatic scallions.'
                    },
                    {
                        'name': 'Steamed Chicken Dim Sums (6 Pcs)',
                        'price': Decimal('199.00'),
                        'is_veg': False,
                        'is_featured': False,
                        'category': 'Chinese',
                        'image': 'https://images.unsplash.com/photo-1496116218417-1a781b1c416c?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.7'),
                        'description': 'Translucent handmade dumplings stuffed with minced seasoned chicken and scallions, served with spicy schezwan dip.'
                    }
                ]
            },
            {
                'name': 'Sweet Bengal & Confectionery',
                'cuisine': 'Desserts & Bakery',
                'image': 'https://images.unsplash.com/photo-1551024709-8f23befc6f87?auto=format&fit=crop&w=800&q=80',
                'rating': Decimal('4.8'),
                'rating_count': 720,
                'delivery_time': '15-25 mins',
                'minimum_order': Decimal('80.00'),
                'cost_for_two': Decimal('250.00'),
                'address': 'Market 1, Chittaranjan Park (CR Park), New Delhi',
                'is_pure_veg': True,
                'is_featured': True,
                'description': 'Fresh Bengali sweets, soft rasgullas, rich mishti doi, and contemporary desserts.',
                'items': [
                    {
                        'name': 'Spongy Kolkata Rasgulla (4 Pcs)',
                        'price': Decimal('110.00'),
                        'is_veg': True,
                        'is_featured': True,
                        'category': 'Desserts & Bakery',
                        'image': 'https://images.unsplash.com/photo-1551024709-8f23befc6f87?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.9'),
                        'description': 'Traditional fresh cottage cheese chenna dumplings soaked in light rose-scented sugar syrup.'
                    },
                    {
                        'name': 'Baked Gulab Jamun Jar',
                        'price': Decimal('149.00'),
                        'is_veg': True,
                        'is_featured': True,
                        'category': 'Desserts & Bakery',
                        'image': 'https://images.unsplash.com/photo-1551024709-8f23befc6f87?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.7'),
                        'description': 'Hot khoya gulab jamuns baked under a layer of saffron condensed milk and almond slivers.'
                    },
                    {
                        'name': 'Clay Pot Mishti Doi (200g)',
                        'price': Decimal('79.00'),
                        'is_veg': True,
                        'is_featured': False,
                        'category': 'Desserts & Bakery',
                        'image': 'https://images.unsplash.com/photo-1587314168485-3236d6710814?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.8'),
                        'description': 'Traditional fermented caramelized sweet yogurt set slowly in earthen clay pots.'
                    }
                ]
            },
            {
                'name': 'Mughal Treat',
                'cuisine': 'Mughlai',
                'image': 'https://images.unsplash.com/photo-1544025162-d76694265947?auto=format&fit=crop&w=800&q=80',
                'rating': Decimal('4.5'),
                'rating_count': 530,
                'delivery_time': '30-40 mins',
                'minimum_order': Decimal('200.00'),
                'cost_for_two': Decimal('600.00'),
                'address': 'Matia Mahal, Near Jama Masjid, Old Delhi',
                'is_pure_veg': False,
                'is_featured': False,
                'description': 'Historic Old Delhi Mughlai kormas, nihari, and tandoori seekh kebabs.',
                'items': [
                    {
                        'name': 'Mutton Rogan Josh Special',
                        'price': Decimal('389.00'),
                        'is_veg': False,
                        'is_featured': True,
                        'category': 'North Indian',
                        'image': 'https://images.unsplash.com/photo-1545247181-516773cae754?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.7'),
                        'description': 'Tender mutton shanks braised in Kashmiri red chilies, fennel powder, and clarified butter.'
                    },
                    {
                        'name': 'Chicken Seekh Kebab (4 Pcs)',
                        'price': Decimal('269.00'),
                        'is_veg': False,
                        'is_featured': False,
                        'category': 'Fast Food & Burgers',
                        'image': 'https://images.unsplash.com/photo-1599488615731-7e5c2823ff28?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.6'),
                        'description': 'Juicy minced chicken blended with ginger, mint, cilantro, and charcoal roasted on iron skewers.'
                    },
                    {
                        'name': 'Khamiri Roti (2 Pcs)',
                        'price': Decimal('45.00'),
                        'is_veg': True,
                        'is_featured': False,
                        'category': 'North Indian',
                        'image': 'https://images.unsplash.com/photo-1601050690597-df0568f70950?auto=format&fit=crop&w=600&q=80',
                        'rating': Decimal('4.5'),
                        'description': 'Yeast-fermented soft and pillowy tandoori flatbread traditionally paired with Mughlai gravies.'
                    }
                ]
            }
        ]

        total_restaurants = 0
        total_items = 0

        for r_data in restaurants_data:
            items_list = r_data.pop('items')
            restaurant, created = Restaurant.objects.get_or_create(
                name=r_data['name'],
                defaults=r_data
            )
            total_restaurants += 1

            for item_data in items_list:
                cat_name = item_data.pop('category', None)
                cat_instance = cat_objs.get(cat_name)

                FoodItem.objects.get_or_create(
                    restaurant=restaurant,
                    name=item_data['name'],
                    defaults={
                        'description': item_data['description'],
                        'price': item_data['price'],
                        'is_veg': item_data['is_veg'],
                        'is_featured': item_data['is_featured'],
                        'image': item_data['image'],
                        'rating': item_data['rating'],
                        'category': cat_instance,
                    }
                )
                total_items += 1

        self.stdout.write(self.style.SUCCESS(f"Populated {total_restaurants} restaurants and {total_items} food items."))

        # 5. Create Sample Orders for Demo User (so Order History has real data to present)
        first_restaurant = Restaurant.objects.first()
        sample_food_1 = FoodItem.objects.filter(restaurant=first_restaurant).first()
        sample_food_2 = FoodItem.objects.filter(restaurant=first_restaurant).last()

        if sample_food_1 and sample_food_2 and not Order.objects.filter(user=student_user).exists():
            demo_order = Order.objects.create(
                user=student_user,
                customer_name=student_user.get_full_name() or 'Yash Malik',
                phone='9876543210',
                delivery_address='Flat 402, Sunshine Residency, Connaught Place',
                city='New Delhi',
                postal_code='110001',
                order_notes='Please ring doorbell twice.',
                status=Order.STATUS_CONFIRMED,
                payment_method='COD',
                payment_status='PENDING'
            )

            OrderItem.objects.create(
                order=demo_order,
                food_item=sample_food_1,
                quantity=2,
                price=sample_food_1.price
            )
            OrderItem.objects.create(
                order=demo_order,
                food_item=sample_food_2,
                quantity=1,
                price=sample_food_2.price
            )
            demo_order.recalculate_totals()
            self.stdout.write(self.style.SUCCESS(f"Created sample order #{demo_order.order_number} for demo user."))

        # 6. Create Sample Contact Message
        if not ContactMessage.objects.exists():
            ContactMessage.objects.create(
                name='Dr. Sharma',
                email='evaluator@university.edu',
                phone='9811223344',
                subject='Project Evaluation Query - WAD 2',
                message='Demonstrating proper contact form submission and storage in SQLite database.'
            )
            self.stdout.write(self.style.SUCCESS("Created sample contact inquiry."))

        self.stdout.write(self.style.SUCCESS("Database seeding completed successfully! All pages are ready for immediate demonstration."))
