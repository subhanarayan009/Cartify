from rest_framework import serializers
from .models import Product, UserDetail, Cart, Order, OrderItem
from django.contrib.auth.hashers import make_password
import re

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = UserDetail
        fields = ['id', 'user_name', 'email', 'password','location','pincode']

    # Username validation
    def validate_user_name(self, value):
        value = value.strip()

        if len(value) < 3:
            raise serializers.ValidationError("Name must be at least 3 characters")

        if not value.replace(' ', '').isalpha():
            raise serializers.ValidationError("Name must contain only letters")

        return value

    # Email validation
    def validate_email(self, value):
        value = value.lower().strip()

        if not re.match(r"[^@]+@[^@]+\.[^@]+", value):
            raise serializers.ValidationError("Enter a valid email address")

        if UserDetail.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email already exists")

        return value

    # Password validation
    def validate_password(self, value):
        if len(value) < 6:
            raise serializers.ValidationError("Password must be at least 6 characters")

        if not any(char.isdigit() for char in value):
            raise serializers.ValidationError("Password must contain at least one number")

        if not any(char.isalpha() for char in value):
            raise serializers.ValidationError("Password must contain letters")

        return value

    # Create user (hash password)
    def create(self, validated_data):
        validated_data['password'] = make_password(validated_data['password'])
        return super().create(validated_data)



class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = [
            'id',
            'product_name',
            'product_price',
            'product_stock',
            'product_image'
        ]
        read_only_fields = fields

class CartSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cart
        fields = ['id', 'user', 'product', 'quantity']

    # Stock validation
    def validate(self, data):
        product = data['product']
        quantity = data['quantity']
        user = data['user']

        existing = Cart.objects.filter(user=user, product=product).first()

        if existing:
            total = existing.quantity + quantity
        else:
            total = quantity

        if total > product.product_stock:
            raise serializers.ValidationError("Stock limit exceeded")

        return data

    # +1 logic (add or update)
    def create(self, validated_data):
        user = validated_data['user']
        product = validated_data['product']
        quantity = validated_data.get('quantity', 1)

        cart_item, created = Cart.objects.get_or_create(
            user=user,
            product=product
        )

        if not created:
            cart_item.quantity += quantity
        else:
            cart_item.quantity = quantity

        cart_item.save()
        return cart_item

class CartDisplaySerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.product_name', read_only=True)
    product_price = serializers.DecimalField(
        source='product.product_price',
        max_digits=10,
        decimal_places=2,
        read_only=True
    )

    class Meta:
        model = Cart
        fields = ['id', 'product', 'product_name', 'product_price', 'quantity']

class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source='product.product_name')

    class Meta:
        model = OrderItem
        fields = ['id', 'product_name', 'quantity', 'price_at_time']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(source='orderitem_set', many=True)

    class Meta:
        model = Order
        fields = ['id', 'total_amount', 'items']

from rest_framework import serializers
from django.contrib.auth.hashers import check_password
from .models import UserDetail


class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')

        try:
            user = UserDetail.objects.get(email=email)
        except UserDetail.DoesNotExist:
            raise serializers.ValidationError("User not found")

        if not check_password(password, user.password):
            raise serializers.ValidationError("Invalid password")

        data['user'] = user
        return data