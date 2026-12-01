import uuid
from decimal import Decimal
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from restaurants.models import TimeStampedModel, FoodItem


class Order(TimeStampedModel):
    """
    Order Model
    Demonstrates OOP: Class variables, Static methods, Method Overriding, Encapsulation.
    """
    # Class Variables: Status Choices
    STATUS_PENDING = 'PENDING'
    STATUS_CONFIRMED = 'CONFIRMED'
    STATUS_PREPARING = 'PREPARING'
    STATUS_OUT_FOR_DELIVERY = 'OUT_FOR_DELIVERY'
    STATUS_DELIVERED = 'DELIVERED'
    STATUS_CANCELLED = 'CANCELLED'

    STATUS_CHOICES = [
        (STATUS_PENDING, 'Order Placed (Pending)'),
        (STATUS_CONFIRMED, 'Order Confirmed'),
        (STATUS_PREPARING, 'Food Being Prepared'),
        (STATUS_OUT_FOR_DELIVERY, 'Out for Delivery'),
        (STATUS_DELIVERED, 'Delivered Successfully'),
        (STATUS_CANCELLED, 'Cancelled'),
    ]

    PAYMENT_CHOICES = [
        ('COD', 'Cash on Delivery'),
        ('UPI', 'UPI (Instant / Mock)'),
        ('CARD', 'Credit / Debit Card (Mock)'),
    ]

    PAYMENT_STATUS_CHOICES = [
        ('PENDING', 'Payment Pending'),
        ('PAID', 'Payment Received'),
    ]

    # Constants (Class Variables)
    DEFAULT_DELIVERY_FEE = Decimal('40.00')
    TAX_RATE = Decimal('0.05')  # 5% GST on restaurant food

    order_number = models.CharField(max_length=50, unique=True, editable=False)
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='orders')
    customer_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=20)
    delivery_address = models.TextField()
    city = models.CharField(max_length=100, default='New Delhi')
    postal_code = models.CharField(max_length=15, default='110001')
    order_notes = models.TextField(blank=True, null=True)

    # Financial details
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))
    delivery_fee = models.DecimalField(max_digits=6, decimal_places=2, default=DEFAULT_DELIVERY_FEE)
    tax_amount = models.DecimalField(max_digits=8, decimal_places=2, default=Decimal('0.00'))
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal('0.00'))

    # Status tracking
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default=STATUS_PENDING)
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES, default='COD')
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='PENDING')

    class Meta:
        ordering = ['-created_at']

    # OOP Concept: Static Method
    @staticmethod
    def generate_order_number():
        """Generates a readable, unique order number with date prefix."""
        now = timezone.now()
        date_str = now.strftime('%Y%m%d')
        random_suffix = uuid.uuid4().hex[:6].upper()
        return f"SB-{date_str}-{random_suffix}"

    # OOP Concept: Method Overriding
    def save(self, *args, **kwargs):
        if not self.order_number:
            self.order_number = self.generate_order_number()
        super().save(*args, **kwargs)

    def __str__(self):
        # OOP Concept: Polymorphism / Method Overriding
        return f"Order #{self.order_number} by {self.customer_name} (₹{self.total_amount})"

    # OOP Concept: Encapsulation (Getters / Properties)
    @property
    def total_items_count(self):
        """Returns total quantity of items ordered."""
        return sum(item.quantity for item in self.items.all())

    @property
    def status_badge_class(self):
        """Returns corresponding CSS badge class based on order status."""
        badge_map = {
            self.STATUS_PENDING: 'badge-warning',
            self.STATUS_CONFIRMED: 'badge-info',
            self.STATUS_PREPARING: 'badge-primary',
            self.STATUS_OUT_FOR_DELIVERY: 'badge-delivery',
            self.STATUS_DELIVERED: 'badge-success',
            self.STATUS_CANCELLED: 'badge-danger',
        }
        return badge_map.get(self.status, 'badge-secondary')

    # OOP Concept: Business Logic Method
    def recalculate_totals(self):
        """Calculates subtotal, tax, and grand total from related OrderItems."""
        items = self.items.all()
        calculated_subtotal = sum(item.price * item.quantity for item in items)
        self.subtotal = calculated_subtotal
        self.tax_amount = round(self.subtotal * self.TAX_RATE, 2)
        # Free delivery over ₹500
        if self.subtotal >= Decimal('500.00'):
            self.delivery_fee = Decimal('0.00')
        else:
            self.delivery_fee = self.DEFAULT_DELIVERY_FEE
        self.total_amount = self.subtotal + self.tax_amount + self.delivery_fee
        self.save(update_fields=['subtotal', 'tax_amount', 'delivery_fee', 'total_amount'])


class OrderItem(models.Model):
    """
    OrderItem represents each individual line item in an Order.
    Demonstrates OOP: Composition, Encapsulation, Methods.
    """
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    food_item = models.ForeignKey(FoodItem, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=8, decimal_places=2, help_text="Unit price at time of purchase")

    class Meta:
        verbose_name = "Order Item"
        verbose_name_plural = "Order Items"

    def __str__(self):
        return f"{self.quantity}x {self.food_item.name} for Order #{self.order.order_number}"

    # OOP Concept: Encapsulation
    @property
    def total_price(self):
        """Calculates the total for this line item."""
        return self.price * self.quantity
