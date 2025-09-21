from rest_framework import serializers

from apps.products.models import Products

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Products
        fields =  "__all__"

class ProductsCreateUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Products
        fields = ("title", "image", "description","categories", "amount")
