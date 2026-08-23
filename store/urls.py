from django.urls import path
from . import views
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from user_accounts import views as account_views
urlpatterns = [
path('', views.storehome, name='storehome'),
path('aboutus', views.aboutus, name='aboutus'),
path('reviews', views.reviews, name='reviews'),
path('campaign', views.campaign, name='campaign'),
path('shop', views.shop, name='shop'), 
path('register', account_views.register_user, name='register'),
path('product/<int:product_id>', views.product, name='product'), 
path('logout_user/', account_views.logout_user, name='logout_user'), 
]
# Add static files support
