from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib import messages
from django.db.models import Q
from django.views.decorators.http import require_POST
from restaurants.models import FoodItem
from .models import Order, OrderItem
from .cart import Cart


def cart_detail_view(request):
    """
    Shopping Cart View:
    Displays all items in the cart, quantity adjustments, bill calculations,
    and proceed to checkout button.
    Demonstrates: Session cart retrieval, dynamic calculations, DTL iteration.
    """
    cart = Cart(request)
    context = {
        'cart': cart,
        'subtotal': cart.get_subtotal(),
        'delivery_fee': cart.get_delivery_fee(),
        'tax': cart.get_tax(),
        'total': cart.get_total(),
        'free_delivery_threshold': Cart.FREE_DELIVERY_THRESHOLD,
        'amount_needed_for_free_delivery': max(Decimal('0.00'), Cart.FREE_DELIVERY_THRESHOLD - cart.get_subtotal()),
    }
    return render(request, 'orders/cart.html', context)


def cart_add_view(request, item_id):
    """
    Add to Cart View:
    Adds item or increments quantity. Supports both regular HTTP redirects and AJAX JSON responses.
    Demonstrates: Handling GET/POST, AJAX / Fetch API integration, Session mutation.
    """
    cart = Cart(request)
    food_item = get_object_or_404(FoodItem, id=item_id, is_available=True)

    quantity = int(request.POST.get('quantity', 1)) if request.method == 'POST' else 1
    cart.add(food_item=food_item, quantity=quantity)

    # Check if this is an AJAX/Fetch request
    is_ajax = request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.GET.get('format') == 'json'

    if is_ajax:
        item_qty = cart.cart.get(str(item_id), {}).get('quantity', 0)
        return JsonResponse({
            'success': True,
            'message': f"Added {food_item.name} to cart.",
            'item_id': item_id,
            'item_name': food_item.name,
            'item_quantity': item_qty,
            'cart_total_items': len(cart),
            'cart_subtotal': float(cart.get_subtotal()),
            'delivery_fee': float(cart.get_delivery_fee()),
            'tax': float(cart.get_tax()),
            'cart_total': float(cart.get_total()),
        })

    messages.success(request, f"Added {food_item.name} to your cart.")
    return redirect(request.META.get('HTTP_REFERER', 'orders:cart_detail'))


def cart_decrement_view(request, item_id):
    """
    Decrements quantity of an item in the cart. Supports AJAX JSON response.
    """
    cart = Cart(request)
    food_item = get_object_or_404(FoodItem, id=item_id)
    cart.decrement(food_item)

    is_ajax = request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.GET.get('format') == 'json'

    if is_ajax:
        item_qty = cart.cart.get(str(item_id), {}).get('quantity', 0)
        return JsonResponse({
            'success': True,
            'message': f"Updated {food_item.name} quantity.",
            'item_id': item_id,
            'item_quantity': item_qty,
            'cart_total_items': len(cart),
            'cart_subtotal': float(cart.get_subtotal()),
            'delivery_fee': float(cart.get_delivery_fee()),
            'tax': float(cart.get_tax()),
            'cart_total': float(cart.get_total()),
        })

    return redirect(request.META.get('HTTP_REFERER', 'orders:cart_detail'))


def cart_remove_view(request, item_id):
    """
    Removes an item completely from the cart. Supports AJAX.
    """
    cart = Cart(request)
    food_item = get_object_or_404(FoodItem, id=item_id)
    cart.remove(food_item)

    is_ajax = request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.GET.get('format') == 'json'

    if is_ajax:
        return JsonResponse({
            'success': True,
            'message': f"Removed {food_item.name} from cart.",
            'item_id': item_id,
            'cart_total_items': len(cart),
            'cart_subtotal': float(cart.get_subtotal()),
            'delivery_fee': float(cart.get_delivery_fee()),
            'tax': float(cart.get_tax()),
            'cart_total': float(cart.get_total()),
        })

    messages.info(request, f"Removed {food_item.name} from your cart.")
    return redirect(request.META.get('HTTP_REFERER', 'orders:cart_detail'))


def cart_clear_view(request):
    """
    Clears all items from the session cart.
    """
    cart = Cart(request)
    cart.clear()
    messages.info(request, "Your cart has been cleared.")
    return redirect('orders:cart_detail')


def checkout_view(request):
    """
    Checkout Page View:
    Handles customer details form and processes order placement.
    Demonstrates: Django POST forms with CSRF protection, input validation,
    database transactions / record creation, and session clearing.
    """
    cart = Cart(request)

    # Empty cart guard
    if cart.is_empty:
        messages.warning(request, "Your cart is empty. Please add items before checking out.")
        return redirect('restaurants:restaurant_list')

    # Prepopulate customer fields if user is authenticated
    initial_data = {}
    if request.user.is_authenticated:
        initial_data['customer_name'] = f"{request.user.first_name} {request.user.last_name}".strip() or request.user.username
        if hasattr(request.user, 'profile'):
            initial_data['phone'] = request.user.profile.phone
            initial_data['delivery_address'] = request.user.profile.address
            initial_data['city'] = request.user.profile.city
            initial_data['postal_code'] = request.user.profile.pincode

    if request.method == 'POST':
        customer_name = request.POST.get('customer_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        delivery_address = request.POST.get('delivery_address', '').strip()
        city = request.POST.get('city', 'New Delhi').strip()
        postal_code = request.POST.get('postal_code', '110001').strip()
        order_notes = request.POST.get('order_notes', '').strip()
        payment_method = request.POST.get('payment_method', 'COD')

        # Form validation
        errors = []
        if not customer_name:
            errors.append("Customer name is required.")
        if not phone or len(phone) < 10:
            errors.append("Please enter a valid 10-digit mobile number.")
        if not delivery_address:
            errors.append("Delivery address is required.")

        if errors:
            for error in errors:
                messages.error(request, error)
        else:
            # Create Order record in Database
            order = Order.objects.create(
                user=request.user if request.user.is_authenticated else None,
                customer_name=customer_name,
                phone=phone,
                delivery_address=delivery_address,
                city=city,
                postal_code=postal_code,
                order_notes=order_notes,
                payment_method=payment_method,
                payment_status='PAID' if payment_method in ['UPI', 'CARD'] else 'PENDING',
                status=Order.STATUS_CONFIRMED,
            )

            # Create OrderItem records from cart items
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    food_item=item['food_item'],
                    quantity=item['quantity'],
                    price=item['price']
                )

            # Recalculate totals and persist
            order.recalculate_totals()

            # Save order number in session history so guest users can track their orders
            history = request.session.get('placed_order_numbers', [])
            history.insert(0, order.order_number)
            request.session['placed_order_numbers'] = history
            request.session.modified = True

            # Clear session cart
            cart.clear()

            messages.success(request, f"Order #{order.order_number} placed successfully!")
            return redirect('orders:order_confirmation', order_number=order.order_number)

    context = {
        'cart': cart,
        'subtotal': cart.get_subtotal(),
        'delivery_fee': cart.get_delivery_fee(),
        'tax': cart.get_tax(),
        'total': cart.get_total(),
        'initial_data': initial_data,
    }
    return render(request, 'orders/checkout.html', context)


def order_confirmation_view(request, order_number):
    """
    Order Confirmation Page:
    Displays celebratory order confirmation, estimated delivery, and items summary.
    """
    order = get_object_or_404(Order, order_number=order_number)
    context = {
        'order': order,
        'items': order.items.select_related('food_item', 'food_item__restaurant'),
    }
    return render(request, 'orders/order_confirmation.html', context)


def order_history_view(request):
    """
    Order History Page:
    Displays previously placed orders.
    Demonstrates: Retrieving user-specific orders via ORM, session fallback for guests,
    and search by phone/order ID.
    """
    search_query = request.GET.get('search', '').strip()
    orders = None

    if search_query:
        # Search by order number or phone
        orders = Order.objects.filter(
            Q(order_number__icontains=search_query) |
            Q(phone__icontains=search_query)
        ).prefetch_related('items__food_item')
    elif request.user.is_authenticated:
        # Logged in user: fetch all orders associated with user
        orders = Order.objects.filter(user=request.user).prefetch_related('items__food_item')
    else:
        # Guest user: fetch orders from session list
        session_orders = request.session.get('placed_order_numbers', [])
        if session_orders:
            orders = Order.objects.filter(order_number__in=session_orders).prefetch_related('items__food_item')
        else:
            orders = Order.objects.none()

    context = {
        'orders': orders,
        'search_query': search_query,
    }
    return render(request, 'orders/order_history.html', context)


def order_detail_view(request, order_number):
    """
    Order Detail View:
    Displays full details of a specific order.
    """
    order = get_object_or_404(Order, order_number=order_number)
    context = {
        'order': order,
        'items': order.items.select_related('food_item', 'food_item__restaurant'),
    }
    return render(request, 'orders/order_detail.html', context)
