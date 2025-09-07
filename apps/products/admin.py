from django.contrib import admin

from apps.products.models import Products
# Register your models here.
@admin.register(Products)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'product', 'image', 'amount')
