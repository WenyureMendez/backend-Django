"""
URL configuration for Automotive project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path, include
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/appointments_insurances/', include('apps.appointments_insurances.urls_viewset')),
    path('api/customers_vehicles/', include('apps.customers_vehicles.urls_viewset')),
    path('api/mechanics_services/', include('apps.mechanics_services.urls_viewset')),
    path('api/billing/', include('apps.billing.urls_viewset')),
    path('api/spareparts/', include('apps.spareparts.urls_viewset')),
    path('api/workorders/', include('apps.workorders.urls_viewset')),
    path('api/', include('apps.appointments_insurances.urls_generic')),
    path('api/', include('apps.billing.urls_generic')),
    path('api/', include('apps.customers_vehicles.urls_generic')),
    path('api/', include('apps.mechanics_services.urls_generic')),
    path('api/', include('apps.spareparts.urls_generic')),
    path('api/', include('apps.workorders.urls_generic')),
]



