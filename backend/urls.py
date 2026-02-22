# myapp/urls.py
from django.contrib import admin
from django.urls import path, re_path
from django.shortcuts import redirect
from backend import views  # Make sure this matches your app name
from django.urls import path
from . import views


urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Authentication
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Dashboard & Settings
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('settings/', views.settings_view, name='settings'),
    path('edit-profile/', views.edit_profile_view, name='edit_profile'),
    
    # Expenses
    path('add-expense/', views.add_expense_view, name='add_expense'),
    path('upload-bill/', views.upload_bill_view, name='upload_bill'),
    path('expenses/', views.expense_list_view, name='expense_list'),
    
    # Chat bot
    path('chat/', views.chat_bot_view, name='chat_bot'),
    
    # Redirect default login URL
    re_path(r'^accounts/login/$', lambda request: redirect('/login/')),
]