
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from app_1 import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app_1.urls')),
    path("accounts/login/", views.login_view, name="login"),
    path("accounts/logout/", views.logout_view, name="logout"),
    path("accounts/register/", views.register_view, name="register"),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
