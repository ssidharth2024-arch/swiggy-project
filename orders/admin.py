from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('food_item', 'quantity', 'price', 'item_total_display')
    can_delete = False

    def item_total_display(self, instance):
        return f"₹{instance.total_price:.2f}"
    item_total_display.short_description = "Line Total"


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'order_number',
        'customer_name',
        'phone',
        'total_amount_display',
        'status',
        'payment_method',
        'payment_status',
        'created_at',
    )
    list_filter = ('status', 'payment_method', 'payment_status', 'created_at')
    search_fields = ('order_number', 'customer_name', 'phone', 'delivery_address')
    list_editable = ('status', 'payment_status')
    readonly_fields = ('order_number', 'created_at', 'updated_at', 'subtotal', 'delivery_fee', 'tax_amount', 'total_amount')
    inlines = [OrderItemInline]
    ordering = ('-created_at',)

    def total_amount_display(self, instance):
        return f"₹{instance.total_amount:.2f}"
    total_amount_display.short_description = "Total Amount"


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'food_item', 'quantity', 'price')
    list_filter = ('order__status',)
    search_fields = ('order__order_number', 'food_item__name')
