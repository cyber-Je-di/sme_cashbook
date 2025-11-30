from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse


# Simple health check endpoint
def health_check(request):
    return JsonResponse({"status": "ok"})


urlpatterns = [
    path('admin/', admin.site.urls),

    # Health Check
    path('api/health/', health_check, name='health-check'),

    # App Routes
    path('api/accounts/', include('apps.accounts.urls')),
    path('api/transactions/', include('apps.transactions.urls')),
    path('api/inventory/', include('apps.inventory.urls')),
    path('api/reporting/', include('apps.reporting.urls')),
    path('api/sync/', include('apps.sync.urls')),
]
