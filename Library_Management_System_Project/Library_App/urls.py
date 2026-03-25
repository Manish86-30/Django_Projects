from django.urls import path
from .import views
from django.contrib.auth import views as auth_views





urlpatterns = [

    # ======================
    # DASHBOARD
    # ======================
    path('', views.home, name='home'),

    # ======================
    # BOOKS
    # ======================
    path('books/', views.book_list, name='book_list'),
    path('books/add/', views.add_book, name='add_book'),
    path('books/edit/<int:book_id>/', views.edit_book, name='edit_book'),
    path('books/delete/<int:book_id>/', views.delete_book, name='delete_book'),

    # ======================
    # MEMBERS
    # ======================
    path('members/', views.member_list, name='member_list'),
    path('members/add/', views.add_member, name='add_member'),
    path('members/edit/<int:member_id>/', views.edit_member, name='edit_member'),
    path('members/delete/<int:member_id>/', views.delete_member, name='delete_member'),

    # ======================
    # ISSUE / RETURN
    # ======================
    path('issue/', views.issue_book, name='issue_book'),
    path('issued/', views.issued_books_list, name='issued_books_list'),
    path('return/<int:issue_id>/', views.return_book, name='return_book'),

    # ======================
    # ACTIVITY LOGS
    # ======================
    path('activity-logs/', views.activity_logs, name='activity_logs'),


    # ======================
    # Login Page
    # ======================
    path('login/', views.login_page, name='login'),


    # ======================
    # Register Page
    # ======================
    path('register/', views.register_page, name='register'),


    # ======================
    # Logout Page
    # ======================
    path('logout/', views.logout_page, name='logout'),



    # ======================
    # Password Change
    # ======================

    path('password-reset/', auth_views.PasswordResetView.as_view(template_name='library/password_file/password_reset.html'),name='password_reset'),

    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(template_name='library/password_file/password_reset_done.html'), name='password_reset_done'),

    #path('password-reset-confirm/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='library/password_file/password_reset_confirm.html'), name='password_reset_confirm'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='library/password_file/password_reset_confirm.html'), name='password_reset_confirm'),

    path('password-reset-complete/', auth_views.PasswordResetCompleteView.as_view(template_name='library/password_file/password_reset_complete.html'), name='password_reset_complete'),

    
    # ======================
    # Password Change
    # ======================

    path('password/', views.password_page, name='password'),
]
