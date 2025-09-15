from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    # Redirect root to health check
    path("", RedirectView.as_view(url="/api/health/", permanent=False), name="root"),

    # Admin
    path("admin/", admin.site.urls),

    # API endpoints
    path("api/", include("api.urls")),            # general API endpoints
    path("api/inventory/", include("inventory.urls")),  # inventory endpoints

    # JWT token endpoints
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    # Allauth (Google login, etc.)
    path("accounts/", include("allauth.urls")),
]
