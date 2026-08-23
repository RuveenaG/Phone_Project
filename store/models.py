from django.db import models
import datetime
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver 

# Categories of Products
class Category(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    # Fixed: Removed 'User' from DateTimeField arguments
    date_modified = models.DateTimeField(auto_now=True) 
    phone = models.CharField(max_length=20, blank=True)
    address1 = models.CharField(max_length=200, blank=True)
    address2 = models.CharField(max_length=200, blank=True)
    city = models.CharField(max_length=200, blank=True)
    state = models.CharField(max_length=200, blank=True)
    zipcode = models.CharField(max_length=200, blank=True)
    country = models.CharField(max_length=200, blank=True)
    old_cart = models.CharField(max_length=200, blank=True, null=True)
    image = models.ImageField(upload_to='uploads/profiles/', default='uploads/profiles/avatar1.png')

    def __str__(self) -> str:
        return str(self.user.username)

# Signal to create profile automatically
@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        user_profile = Profile(user=instance)
        user_profile.save()


# All of our Products
class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(default=0, decimal_places=2, max_digits=6)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, default=1)
    description = models.CharField(max_length=250, default='', blank=True, null=True)
    more_info = models.TextField(max_length=1000, default='', blank=True, null=True)
    image = models.ImageField(upload_to='uploads/product/')
    is_sale = models.BooleanField(default=False)
    sale_price = models.DecimalField(default=0, decimal_places=2, max_digits=6)
   
    def __str__(self):
        return self.name


# Customer Orders
class Order(models.Model):
    STATUS_CHOICES = [
        ('unpaid', 'Unpaid'),
        ('paid', 'Paid'),
        ('delivered', 'Delivered'),
        ('deleted', 'Deleted')
    ]

    # ManyToMany link through OrderProduct
    products = models.ManyToManyField(Product, through='OrderProduct')
    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    address = models.CharField(max_length=100, default='', blank=True)
    phone = models.CharField(max_length=20, default='', blank=True)
    date = models.DateField(default=datetime.datetime.today)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='unpaid')
    total = models.DecimalField(default=0, decimal_places=2, max_digits=10, blank=True)
    pay_reference = models.CharField(max_length=50, default='', blank=True) # Fixed spelling
    delivery_ref = models.CharField(max_length=50, default='', blank=True) # Fixed spelling

    def __str__(self):
        return f"Order {self.id} - {self.customer.username}"


# Link Table for Order and Product (Stores specific item data at time of purchase)
class OrderProduct(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    # soldprice captures the price at the moment of sale, in case the product price changes later
    soldprice = models.DecimalField(default=0, decimal_places=2, max_digits=6)

    def __str__(self):
        return f"{self.order.id} - {self.product.name}"


class CartItem(models.Model): 
    product = models.ForeignKey(Product, on_delete=models.CASCADE) 
    quantity = models.PositiveIntegerField(default=0) 
    user = models.ForeignKey(User, on_delete=models.CASCADE) 
    date_added = models.DateTimeField(auto_now_add=True) 
    purchase = models.BooleanField(default=True, blank=True) 
    def __str__(self): 
        return f'{self.quantity} x {self.product.name}' 