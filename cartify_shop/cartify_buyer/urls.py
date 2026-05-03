from django.urls import path
from . import views

urlpatterns = [

    # AUTH
    path('signup/', views.signup),
    path('login/', views.login),

    # PRODUCTS
    path('products/', views.product_list),
    path('products/<int:id>/', views.product_detail),

    # CART
    path('cart/add/', views.add_to_cart),
    path('cart/view/', views.view_cart),
    path('cart/update/<int:id>/', views.update_cart),
    path('cart/remove/<int:id>/', views.remove_from_cart),
    path('cart/clear/', views.clear_cart),

    # ORDERS
    path('order/place/', views.place_order),
    path('order/view/', views.view_orders),
]