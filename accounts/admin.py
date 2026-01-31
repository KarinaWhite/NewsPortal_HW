from django.contrib import admin
from .models import Staff, Product, Order, ProductOrder

admin.site.register(Staff)
admin.site.register(Product)
admin.site.register(Order)
admin.site.register(ProductOrder)
# Register your models here.
