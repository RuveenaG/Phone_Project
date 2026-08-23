from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from store import views as storeviews
from user_accounts import views as account_views
urlpatterns = [
path('admin/', admin.site.urls),
path('', storeviews.storehome),
path('store/', include('store.urls')),
path('user_accounts/', include('user_accounts.urls')),
path('utility/', include('utility.urls')),
path('register_user/', account_views.register_user, name='register_user_root'),
]  + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
 
 