from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db import transaction

from .models import Product, Cart, Order, OrderItem
from .serializers import *

@api_view(['GET'])
def product_list(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def product_detail(request, id):
    try:
        product = Product.objects.get(id=id)
        serializer = ProductSerializer(product)
        return Response(serializer.data)
    except Product.DoesNotExist:
        return Response({"error": "Product not found"}, status=404)
    
@api_view(['POST'])
def signup(request):
    serializer = UserSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User created successfully"})

    return Response(serializer.errors, status=400)

@api_view(['POST'])
def login(request):
    serializer = LoginSerializer(data=request.data)

    if serializer.is_valid():
        user = serializer.validated_data['user']

        return Response({
            "message": "Login successful",
            "user_id": user.id,
            "user_name": user.user_name,
            "email": user.email
        })

    return Response(serializer.errors, status=400)

@api_view(['POST'])
def add_to_cart(request):
    serializer = CartSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Added to cart"})

    return Response(serializer.errors, status=400)

@api_view(['GET'])
def view_cart(request):
    user_id = request.GET.get('user')

    if not user_id:
        return Response({"error": "User id required"}, status=400)

    cart_items = Cart.objects.filter(user_id=user_id)
    serializer = CartDisplaySerializer(cart_items, many=True)

    return Response(serializer.data)

@api_view(['PUT'])
def update_cart(request, id):
    try:
        cart_item = Cart.objects.get(id=id)

        try:
            quantity = int(request.data.get('quantity'))
        except:
            return Response({"error": "Invalid quantity"}, status=400)

        if quantity <= 0:
            return Response({"error": "Quantity must be greater than 0"}, status=400)

        if quantity > cart_item.product.product_stock:
            return Response({"error": "Stock limit exceeded"}, status=400)

        cart_item.quantity = quantity
        cart_item.save()

        return Response({"message": "Cart updated"})

    except Cart.DoesNotExist:
        return Response({"error": "Item not found"}, status=404)
    
@api_view(['DELETE'])
def remove_from_cart(request, id):
    try:
        cart_item = Cart.objects.get(id=id)
        cart_item.delete()
        return Response({"message": "Item removed from cart"})
    except Cart.DoesNotExist:
        return Response({"error": "Item not found"}, status=404)
    
@api_view(['DELETE'])
def clear_cart(request):
    user_id = request.GET.get('user')

    if not user_id:
        return Response({"error": "User id required"}, status=400)

    Cart.objects.filter(user_id=user_id).delete()

    return Response({"message": "Cart cleared"})

@api_view(['GET'])
def view_orders(request):
    user_id = request.GET.get('user')

    orders = Order.objects.filter(
        user_id=user_id
    ).prefetch_related('orderitem_set__product')

    serializer = OrderSerializer(orders, many=True)

    return Response(serializer.data)

@api_view(['POST'])
def place_order(request):
    user_id = request.data.get('user')

    cart_items = Cart.objects.select_related('product').filter(
        user_id=user_id
    )

    if not cart_items.exists():
        return Response({
            "message": "Cart is empty"
        }, status=400)

    total_amount = 0

    # Calculate total
    for item in cart_items:
        total_amount += item.product.product_price * item.quantity

    # Create order
    order = Order.objects.create(
        user_id=user_id,
        total_amount=total_amount
    )

    # Save order items + update stock
    for item in cart_items:
        product = item.product

        # Stock check
        if product.product_stock < item.quantity:
            return Response({
                "message": f"Not enough stock for {product.product_name}"
            }, status=400)

        # Reduce stock
        product.product_stock -= item.quantity
        product.save()

        # Save ordered item
        OrderItem.objects.create(
            order=order,
            product=product,
            quantity=item.quantity,
            price_at_time=product.product_price
        )

    # Clear cart
    cart_items.delete()

    return Response({
        "message": "Order placed successfully",
        "order_id": order.id,
        "total_amount": total_amount
    })