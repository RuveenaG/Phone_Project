from django.urls import path
from . import views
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
path('add_to_cart/<int:product_id>/',views.add_to_cart, name='add_to_cart'),  
path('view_cart/', views.view_cart, name='view_cart'), 
path('remove_from_cart/<int:item_id>/', views.remove_from_cart, 
name='remove_from_cart'), 
path('create_order/', views.create_order, name='create_order'), 
path('order_details/<int:order_id>', views.order_details, name='order_details'),
]
# Add static files support
