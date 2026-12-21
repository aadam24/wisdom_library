"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from wisdom import views
from wisdom.weather import weather
from django.contrib.auth.views import LoginView, LogoutView


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('delete/<int:quote_id>/', views.delete_quote, name='delete_quote'),
    path('edit/<int:quote_id>/', views.edit_quote, name='edit_quote'),
    path('api/quotes/', views.quotes_api, name='quotes_api'),

    path('pogoda/', weather, name='weather'),

    path('logowanie/', LoginView.as_view(
    template_name='wisdom/login.html',
    next_page='home'
), name='login'),

path('wylogowanie/', LogoutView.as_view(
    next_page='home'
), name='logout'),
]
