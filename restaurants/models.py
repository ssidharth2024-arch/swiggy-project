from django.db import models
from django.utils.text import slugify


class TimeStampedModel(models.Model):
    """
    OOP Concept: Abstraction & Inheritance
    An abstract base class that provides self-updating
    'created_at' and 'updated_at' fields for all child models.
    """
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True  # Abstraction: Cannot be instantiated as its own database table


class Category(TimeStampedModel):
    """
    Food Category (e.g., Biryani, Burgers, Pizzas, Desserts, Chinese, North Indian)
    """
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    image = models.CharField(
        max_length=500,
        help_text="Image URL or static path for category icon/banner"
    )
    description = models.TextField(blank=True, null=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['display_order', 'name']

    def save(self, *args, **kwargs):
        # OOP Concept: Method Overriding
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        # OOP Concept: Polymorphism / Method Overriding
        return self.name

    @property
    def item_count(self):
        # OOP Concept: Encapsulation (computed property)
        return self.food_items.filter(is_available=True).count()


class Restaurant(TimeStampedModel):
    """
    Restaurant Model
    Demonstrating OOP: Class variables, Encapsulation, Methods, and Overriding.
    """
    # Class variables (Constants shared across all instances)
    DEFAULT_MIN_ORDER = 99.00
    RATING_EXCELLENT_THRESHOLD = 4.0

    CUISINE_CHOICES = [
        ('North Indian', 'North Indian'),
        ('South Indian', 'South Indian'),
        ('Biryani', 'Biryani'),
        ('Chinese', 'Chinese'),
        ('Italian & Pizza', 'Italian & Pizza'),
        ('Fast Food & Burgers', 'Fast Food & Burgers'),
        ('Desserts & Bakery', 'Desserts & Bakery'),
        ('Healthy & Salads', 'Healthy & Salads'),
        ('Mughlai', 'Mughlai'),
    ]

    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=180, unique=True, blank=True)
    description = models.TextField(help_text="Short description or tagline")
    cuisine = models.CharField(max_length=80, choices=CUISINE_CHOICES, default='North Indian')
    image = models.CharField(max_length=500, help_text="Image URL for restaurant banner/card")
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=4.2)
    rating_count = models.PositiveIntegerField(default=120)
    delivery_time = models.CharField(max_length=30, default="25-35 mins")
    minimum_order = models.DecimalField(max_digits=6, decimal_places=2, default=DEFAULT_MIN_ORDER)
    cost_for_two = models.DecimalField(max_digits=6, decimal_places=2, default=350.00)
    address = models.CharField(max_length=255)
    is_pure_veg = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ['-rating', 'name']

    def save(self, *args, **kwargs):
        # OOP Concept: Method Overriding to auto-slugify
        if not self.slug:
            base_slug = slugify(self.name)
            slug = base_slug
            counter = 1
            while Restaurant.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        # OOP Concept: Polymorphism / Method Overriding
        return f"{self.name} ({self.cuisine})"

    # OOP Concept: Encapsulation using @property
    @property
    def is_highly_rated(self):
        """Checks if the restaurant meets the high rating benchmark."""
        return self.rating >= self.RATING_EXCELLENT_THRESHOLD

    @property
    def total_menu_items(self):
        return self.food_items.filter(is_available=True).count()

    # OOP Concept: Static Method (Utility function associated with the class)
    @staticmethod
    def get_available_cuisines():
        """Returns a sorted list of unique cuisines currently registered."""
        return Restaurant.objects.filter(is_active=True).values_list('cuisine', flat=True).distinct()


class FoodItem(TimeStampedModel):
    """
    Food Item / Menu Item belonging to a restaurant.
    """
    restaurant = models.ForeignKey(
        Restaurant,
        on_delete=models.CASCADE,
        related_name='food_items'
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='food_items'
    )
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True, help_text="Ingredients, flavor profile, details")
    price = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.CharField(max_length=500, help_text="Image URL for food item")
    is_veg = models.BooleanField(default=True, help_text="True for Veg, False for Non-Veg")
    is_available = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=4.3)

    class Meta:
        ordering = ['category', 'name']

    def __str__(self):
        food_type = "Veg" if self.is_veg else "Non-Veg"
        return f"{self.name} - ₹{self.price} [{food_type}] ({self.restaurant.name})"

    # OOP Concept: Encapsulation
    @property
    def formatted_price(self):
        return f"₹{self.price:.2f}"


class ContactMessage(TimeStampedModel):
    """
    Stores contact/feedback messages submitted via the Contact Us page.
    """
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=150)
    message = models.TextField()
    is_resolved = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Message from {self.name} - {self.subject}"
