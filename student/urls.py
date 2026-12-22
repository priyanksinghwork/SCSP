"""
URL configuration for student project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include("portal.urls")),
]

from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from django.core.management import call_command
from django.contrib.auth import get_user_model


def setup_db(request):
    try:
        call_command('migrate', interactive=False)
        try:
            call_command('loaddata', 'data.json')
        except Exception:
            pass
        User = get_user_model()
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
        return HttpResponse("Success: Database tables aur admin user ban gaya hai!")
    except Exception as e:
        return HttpResponse(f"Error: {str(e)}", status=500)


urlpatterns = [
    path('admin/', admin.site.urls),
    path('setup-db-now/', setup_db),
    path('', include("portal.urls")),
]
