from .cart import Cart


def cart_context(request):
    """
    Django Context Processor:
    Injects the active Cart object and item count into every template context.
    Demonstrates Django Template context processing.
    """
    cart = Cart(request)
    return {
        'cart': cart,
        'cart_total_items': len(cart),
        'cart_subtotal': cart.get_subtotal(),
    }
