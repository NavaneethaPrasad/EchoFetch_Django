"""
URL configuration for echofechprj project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from echofechapp import views as echo_views
from driverapp import views as driver_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',echo_views.home),
    path('customer_login/',echo_views.user_login),
    path('customer_registration/',echo_views.user_registration),
    path('customer_home/',echo_views.customer_home),
    path('edit_profile/', echo_views.edit_profile),
    path('logout/', echo_views.logout_user),
    path('residential_pickup/', echo_views.residential_trash_pickup, name='residential_pickup'),
    path('pickup_success/', echo_views.pickup_success, name='pickup_success'),
    path('bulk_trash/',echo_views.bulk_trash_pickup),
    path('commercial_trash/',echo_views.commercial_trash_pickup),
    path('driver_login/', driver_views.driver_login),
    path('driver_registration/',driver_views.driver_registration),
    path('driver_home/', driver_views.driver_home, name='driver_home'),
    path('residential_request/', driver_views.residential_requests, name='residential_requests')
]+ static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
