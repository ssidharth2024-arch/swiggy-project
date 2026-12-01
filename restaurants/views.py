from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q
from .models import Restaurant, Category, FoodItem, ContactMessage


def home_view(request):
    """
    Home Page View:
    Displays hero section, search bar, top categories, popular restaurants,
    and featured food items.
    Demonstrates: Django ORM queries (filtering, slicing, order_by).
    """
    # Fetch active categories ordered by display_order
    categories = Category.objects.all()[:8]

    # Fetch top rated popular restaurants
    popular_restaurants = Restaurant.objects.filter(is_active=True).order_by('-rating')[:6]

    # Fetch featured food items with related restaurant data (select_related for query optimization)
    featured_items = FoodItem.objects.filter(
        is_available=True,
        is_featured=True
    ).select_related('restaurant', 'category')[:8]

    context = {
        'categories': categories,
        'popular_restaurants': popular_restaurants,
        'featured_items': featured_items,
    }
    return render(request, 'restaurants/home.html', context)


def restaurant_list_view(request):
    """
    Restaurant Listing View:
    Displays restaurants with search, cuisine filters, veg filter, and sorting.
    Demonstrates: Complex Django ORM Q lookups, GET request parameter handling.
    """
    query = request.GET.get('q', '').strip()
    cuisine_filter = request.GET.get('cuisine', '').strip()
    veg_only = request.GET.get('veg', '') == '1'
    sort_by = request.GET.get('sort', 'rating')

    # Base QuerySet
    restaurants = Restaurant.objects.filter(is_active=True)

    # Search filter (across name, description, cuisine, or food item names)
    if query:
        restaurants = restaurants.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(cuisine__icontains=query) |
            Q(food_items__name__icontains=query)
        ).distinct()

    # Cuisine filter
    if cuisine_filter:
        restaurants = restaurants.filter(cuisine__iexact=cuisine_filter)

    # Pure veg filter
    if veg_only:
        restaurants = restaurants.filter(is_pure_veg=True)

    # Sorting
    if sort_by == 'rating':
        restaurants = restaurants.order_by('-rating')
    elif sort_by == 'cost_asc':
        restaurants = restaurants.order_by('cost_for_two')
    elif sort_by == 'cost_desc':
        restaurants = restaurants.order_by('-cost_for_two')
    elif sort_by == 'delivery':
        restaurants = restaurants.order_by('delivery_time')

    # Available cuisines for filter pills
    available_cuisines = [c[0] for c in Restaurant.CUISINE_CHOICES]

    context = {
        'restaurants': restaurants,
        'query': query,
        'selected_cuisine': cuisine_filter,
        'veg_only': veg_only,
        'sort_by': sort_by,
        'available_cuisines': available_cuisines,
        'total_count': restaurants.count(),
    }
    return render(request, 'restaurants/restaurant_list.html', context)


def restaurant_detail_view(request, slug):
    """
    Restaurant Details Page:
    Displays detailed restaurant profile and categorised food menu items.
    Demonstrates: Dynamic URL routing, reverse relationships (related_name),
    nested category grouping.
    """
    restaurant = get_object_or_404(Restaurant, slug=slug, is_active=True)

    # Group food items by category for this restaurant
    food_items = restaurant.food_items.filter(is_available=True).select_related('category')

    # Extract distinct categories that actually have items in this restaurant
    categories_dict = {}
    uncategorized = []

    for item in food_items:
        if item.category:
            cat_name = item.category.name
            if cat_name not in categories_dict:
                categories_dict[cat_name] = []
            categories_dict[cat_name].append(item)
        else:
            uncategorized.append(item)

    context = {
        'restaurant': restaurant,
        'menu_by_category': categories_dict,
        'uncategorized_items': uncategorized,
        'total_items': food_items.count(),
    }
    return render(request, 'restaurants/restaurant_detail.html', context)


def about_view(request):
    """
    About Page:
    Highlights project architecture, team details, and WAD 2 syllabus implementation.
    """
    return render(request, 'restaurants/about.html')


def contact_view(request):
    """
    Contact Us Page:
    Handles GET (display form) and POST (submit message with CSRF and validation).
    Demonstrates: Form handling, CSRF token validation, Django Messages framework.
    """
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        subject = request.POST.get('subject', '').strip()
        message_text = request.POST.get('message', '').strip()

        # Validation
        if not name or not email or not subject or not message_text:
            messages.error(request, "Please fill in all required fields.")
        elif '@' not in email:
            messages.error(request, "Please enter a valid email address.")
        else:
            ContactMessage.objects.create(
                name=name,
                email=email,
                phone=phone,
                subject=subject,
                message=message_text
            )
            messages.success(request, f"Thank you, {name}! Your message has been received. We will get back to you shortly.")
            return redirect('restaurants:contact')

    return render(request, 'restaurants/contact.html')
