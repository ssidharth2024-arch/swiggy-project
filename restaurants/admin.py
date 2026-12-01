from django.contrib import admin
from .models import Category, Restaurant, FoodItem, ContactMessage


class FoodItemInline(admin.TabularInline):
    model = FoodItem
    extra = 1
    fields = ('name', 'category', 'price', 'is_veg', 'is_available', 'is_featured')


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'display_order', 'item_count', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)
    ordering = ('display_order', 'name')


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'cuisine', 'rating', 'delivery_time', 'minimum_order', 'cost_for_two', 'is_pure_veg', 'is_active', 'is_featured')
    list_filter = ('cuisine', 'is_pure_veg', 'is_active', 'is_featured')
    search_fields = ('name', 'cuisine', 'address')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [FoodItemInline]
    ordering = ('-rating', 'name')


@admin.register(FoodItem)
class FoodItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'restaurant', 'category', 'price', 'is_veg', 'is_available', 'is_featured', 'rating')
    list_filter = ('restaurant', 'category', 'is_veg', 'is_available', 'is_featured')
    search_fields = ('name', 'restaurant__name', 'description')
    list_editable = ('price', 'is_available', 'is_featured')
    ordering = ('restaurant', 'category', 'name')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'subject', 'created_at', 'is_resolved')
    list_filter = ('is_resolved', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    list_editable = ('is_resolved',)
    readonly_fields = ('created_at', 'updated_at')
