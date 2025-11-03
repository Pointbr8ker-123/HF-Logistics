from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [
    path('', include('dashboard.urls')),
    path('delivery/', include('delivery.urls')),
    path('accounts/', include('users.urls')),
    path('admin/', admin.site.urls),
    path('payment/', include('payment.urls')),
    path("__reload__/", include("django_browser_reload.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
