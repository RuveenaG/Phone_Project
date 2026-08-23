from unicodedata import category

from django.shortcuts import render
from urllib3 import request

from store.models import Category, Product


def storehome(request):
    products = Product.objects.all()
    return render(request, 'store/storehome.html',  {'title': 'Home', 'products': products})

def aboutus(request): 
    return render(request, 'store/aboutus.html', {'title': 'About Us'}) 

def reviews(request):
    return render(request, 'store/reviews.html',    {'title': 'Reviews'})

def campaign (request):
    return render(request, 'store/campaign.html', {'title': 'Campaign'})

def shop(request, category = None): 
    category = request.GET.get('category', category)
    if category: 
        category = Category.objects.get(name=category) 
        products = Product.objects.filter(category=category) 
        return render(request, 'store/shop.html', {'products': products, 'category' : category, 'title': category}) 
    else: 
        products = Product.objects.all() 
    return render(request, 'store/shop.html', {'products': products,'title': 'All Phones' })

def product(request, product_id): 
    selected_product = Product.objects.get(id=product_id) 
    return render(request, 'store/product.html', {'product' : selected_product, 'title': selected_product.name })

def categories(request): 
    categories = Category.objects.all() 
    return {'categories': categories} 