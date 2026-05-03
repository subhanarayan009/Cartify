from django.db import models

# Create your models here.
class UserDetail(models.Model):
    user_name=models.CharField(max_length=100,blank=False,null=False)
    email=models.EmailField(unique=True,blank=False,null=False)
    password=models.CharField(blank=True,null=True,max_length=10)
    location=models.TextField( blank=True,null=True)
    pincode=models.CharField(max_length=20,null=True,blank=True)


    def __str__(self):
        return self.user_name

class Product(models.Model):
    product_name=models.CharField(max_length=200)
    product_price=models.DecimalField(max_digits=12,decimal_places=2)
    product_stock=models.IntegerField(default=0)
    product_image=models.ImageField(upload_to='products/')

    def __str__(self):
        return self.product_name
class Cart(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    user=models.ForeignKey(UserDetail,on_delete=models.CASCADE)
    quantity=models.IntegerField(default=1)

    def __str__(self):
        return f"{self.user.user_name} - {self.product.product_name}"

class Order(models.Model):
    user = models.ForeignKey(UserDetail, on_delete=models.CASCADE)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    
    status = models.CharField(
        max_length=20,
        choices=[
            ('PLACED', 'Placed'),
            ('SHIPPED', 'Shipped'),
            ('DELIVERED', 'Delivered'),
        ],
        default='PLACED'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order {self.id} - {self.user.user_name}"


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    quantity = models.IntegerField(default=1)
    price_at_time = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.product.product_name} ({self.quantity})"