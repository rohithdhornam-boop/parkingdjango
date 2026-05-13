from django.contrib import admin
from django.urls import path
from parking_app import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.user_login, name='login'), # ADD THIS

    path('LOGINPAGE', views.LOGINPAGE , name='LOGINPAGE'),
    path('category', views.category, name='category'),
    path('dashboard', views.dashboard, name='dashboard'),
    path('entry', views.entry, name='entry'),
    path('manage', views.manage, name='manage'),
    path('reports', views.reports, name='reports'),
    path('accountsettings', views.accountsettings, name='accountsettings'),
    path('search', views.search, name='search'),
   
]