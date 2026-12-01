from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# Customize Django Admin site branding
admin.site.site_header = "BiteBox Administration"
admin.site.site_title = "BiteBox Admin Portal"
admin.site.index_title = "Food Delivery Management Dashboard"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('restaurants.urls', namespace='restaurants')),
    path('orders/', include('orders.urls', namespace='orders')),
    path('accounts/', include('accounts.urls', namespace='accounts')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
