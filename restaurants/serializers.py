from rest_framework import serializers

from .models import MenuItem, Restaurant


class RestaurantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields = [
            "id",
            "name",
            "address",
            "phone",
            "is_active",
            "opening_time",
            "closing_time",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]


class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        fields = [
            "id",
            "restaurant",
            "name",
            "category",
            "description",
            "price",
            "preparation_time",
            "is_available",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]
