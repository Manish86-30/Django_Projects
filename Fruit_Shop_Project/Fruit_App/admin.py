from django.contrib import admin
from .models import Product, Order, OrderItem, CartItem



@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price')


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('user', 'name', 'phone', 'address', 'city', 'state', 'pincode', 'payment_method', 'total', 'created_at')


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'product', 'quantity', 'price')



@admin.register(CartItem)
class CartitemAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'quantity')