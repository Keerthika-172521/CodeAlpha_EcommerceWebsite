
from django.contrib import admin
from .models import Product

admin.site.register(Product)
from .models import Order, OrderItem

admin.site.register(Order)
admin.site.register(OrderItem)
