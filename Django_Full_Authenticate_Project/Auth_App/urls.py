from django.urls import path, include
from django.contrib.auth import views as auth_views
from .import views



urlpatterns = [
    path('', views.homepage, name='home'),
    path('login/', views.login_page, name='login',),
    path('logout/', views.logout_page, name='logout'),
    path('register/', views.register_page, name='register'),
    path('check/', views.email_sent, name='check'),
    path('change/', views.change_password, name='change'),

    # Password Change by Email
    
    path('activate/<uidb64>/<token>/', views.activate, name='activate'),
    path('password_reset/', auth_views.PasswordResetView.as_view(template_name='password_reset.html'), name='reset_password'),
    path('password_reset_done/', auth_views.PasswordResetDoneView.as_view(template_name='password_reset_done.html'), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='password_reset_confirm.html'), name='password_reset_confirm'),
    path('password_reset_complete/', auth_views.PasswordResetCompleteView.as_view(template_name='password_reset_complete.html'), name='password_reset_complete'),
   

]