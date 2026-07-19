from django.shortcuts import render
from urllib3 import request

from store.models import Product


def storehome(request):
    return render(request, 'store/storehome.html',  {'title': 'Home'})

def aboutus(request): 
    return render(request, 'store/aboutus.html', {'title': 'About Us'}) 

def reviews(request):
    return render(request, 'store/reviews.html',    {'title': 'Reviews'})

def campaign (request):
    return render(request, 'store/campaign.html', {'title': 'Campaign'})

def shop(request): 
    return render(request, 'store/shop.html', {'title': 'All Phones'})

def product(request, product_id): 
    product = Product.objects.get(id=product_id) 
    return render(request, 'store/product.html', {'product' : product, 'title': product.name }) 