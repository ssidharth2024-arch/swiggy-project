from decimal import Decimal
from restaurants.models import FoodItem


class Cart:
    """
    OOP Concept: Custom Service Class / Encapsulation & Data Hiding
    Manages the customer's shopping cart stored in Django session.
    Provides clean abstraction over session manipulation.
    """
    SESSION_KEY = 'cart_session_data'
    DELIVERY_FEE = Decimal('40.00')
    FREE_DELIVERY_THRESHOLD = Decimal('500.00')
    TAX_RATE = Decimal('0.05')  # 5% GST

    def __init__(self, request):
        """
        OOP Concept: Constructor
        Initializes cart from request session or creates an empty one.
        """
        self.session = request.session
        cart = self.session.get(self.SESSION_KEY)
        if not cart:
            cart = self.session[self.SESSION_KEY] = {}
        self.cart = cart

    def add(self, food_item, quantity=1, override_quantity=False):
        """
        Add a food item to the cart or update its quantity.
        """
        item_id = str(food_item.id)
        if item_id not in self.cart:
            self.cart[item_id] = {
                'quantity': 0,
                'price': str(food_item.price),
                'restaurant_id': food_item.restaurant_id,
                'restaurant_name': food_item.restaurant.name,
            }

        if override_quantity:
            self.cart[item_id]['quantity'] = max(1, quantity)
        else:
            self.cart[item_id]['quantity'] += quantity

        self.save()

    def decrement(self, food_item):
        """
        Decrease quantity by 1, removing item if quantity drops to 0.
        """
        item_id = str(food_item.id)
        if item_id in self.cart:
            self.cart[item_id]['quantity'] -= 1
            if self.cart[item_id]['quantity'] <= 0:
                del self.cart[item_id]
            self.save()

    def remove(self, food_item):
        """
        Remove a food item completely from cart.
        """
        item_id = str(food_item.id)
        if item_id in self.cart:
            del self.cart[item_id]
            self.save()

    def clear(self):
        """
        Remove cart from session.
        """
        if self.SESSION_KEY in self.session:
            del self.session[self.SESSION_KEY]
            self.save()

    def save(self):
        """
        Mark session as modified to ensure persistence.
        """
        self.session.modified = True

    def __iter__(self):
        """
        OOP Concept: Iterator Protocol (Magic Method __iter__)
        Enables iterating over cart items directly in templates and views:
        for item in cart: ...
        """
        food_ids = self.cart.keys()
        # Fetch food items from database using Django ORM select_related for efficiency
        food_items = FoodItem.objects.filter(id__in=food_ids).select_related('restaurant', 'category')
        food_map = {str(item.id): item for item in food_items}

        for item_id, item_data in list(self.cart.items()):
            food_item = food_map.get(item_id)
            if food_item:
                item_dict = dict(item_data)
                item_dict['food_item'] = food_item
                item_dict['item_id'] = item_id
                price = Decimal(item_dict['price'])
                quantity = item_dict['quantity']
                item_dict['price'] = price
                item_dict['total_price'] = price * quantity
                yield item_dict
            else:
                # Food item no longer exists in DB, clean up from cart
                del self.cart[item_id]
                self.save()

    def __len__(self):
        """
        OOP Concept: Magic Method __len__
        Returns total count of all items (quantities combined) in cart.
        """
        return sum(item['quantity'] for item in self.cart.values())

    @property
    def is_empty(self):
        """Checks if cart is empty."""
        return len(self.cart) == 0

    def get_subtotal(self):
        """
        Calculate total price of all items before taxes and delivery.
        """
        return sum(Decimal(item['price']) * item['quantity'] for item in self.cart.values())

    def get_delivery_fee(self):
        """
        Calculate delivery fee. Free delivery if subtotal exceeds threshold.
        """
        if self.is_empty:
            return Decimal('0.00')
        subtotal = self.get_subtotal()
        if subtotal >= self.FREE_DELIVERY_THRESHOLD:
            return Decimal('0.00')
        return self.DELIVERY_FEE

    def get_tax(self):
        """
        Calculates 5% GST on the subtotal.
        """
        if self.is_empty:
            return Decimal('0.00')
        return round(self.get_subtotal() * self.TAX_RATE, 2)

    def get_total(self):
        """
        Calculate final total amount payable.
        """
        if self.is_empty:
            return Decimal('0.00')
        return self.get_subtotal() + self.get_delivery_fee() + self.get_tax()

    def get_restaurant_info(self):
        """
        Returns the primary restaurant for items in the cart if any.
        """
        if not self.cart:
            return None
        first_item = next(iter(self.cart.values()))
        return {
            'id': first_item.get('restaurant_id'),
            'name': first_item.get('restaurant_name'),
        }
