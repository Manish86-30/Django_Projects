from django.urls import path
from .import views
from django.contrib.auth import views as auth_views



urlpatterns = [
    path('register/', views.Register_Page, name='register'),
    path('login/', views.Login_Page, name='login'),
    path('logout/', views.Logout_Page, name='logout'),
    path("change/", views.change_password, name="change"),
    path('', views.Home_Page, name='home'),



    # Password Change by Email

    #path('activate/<uidb64>/<token>/', views.activate, name='activate'),
    

    path('password_reset/', auth_views.PasswordResetView.as_view(template_name="app/authentication/password_reset.html"), name='password_reset'),
    path('password_reset_done/', auth_views.PasswordResetDoneView.as_view(template_name="app/authentication/password_reset_done.html"), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name="app/authentication/password_reset_confirm.html"), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name="app/authentication/password_reset_complete.html"), name='password_reset_complete'),
   


]



