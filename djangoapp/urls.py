
from django.urls import path
from . import views

urlpatterns = [

    # Home and Internship Management
    path('', views.home, name='home'),
    path('internships/', views.internships, name='internships'),

    # AJAX Internship Search
    path('internship-search/', views.internship_search, name='internship_search'),

    # Add Records
    path('add-company/', views.add_company, name='add_company'),
    path('add-internship/', views.add_internship, name='add_internship'),
    path('add-skill/', views.add_skill, name='add_skill'),
    path('add-application-skill/', views.add_application_skill, name='add_application_skill'),

    # User Edit and Delete
    path('edit-student/<int:id>/', views.edit_student, name='edit_student'),
    path('delete-student/<int:id>/', views.delete_student, name='delete_student'),

    # Company Edit and Delete
    path('edit-company/<int:id>/', views.edit_company, name='edit_company'),
    path('delete-company/<int:id>/', views.delete_company, name='delete_company'),

    # Internship Edit and Delete
    path('edit-internship/<int:id>/', views.edit_internship, name='edit_internship'),
    path('delete-internship/<int:id>/', views.delete_internship, name='delete_internship'),

    # Application Edit and Delete
    path('apply/', views.apply, name='apply'),
    path('edit/<int:id>/', views.edit_application, name='edit_application'),
    path('delete/<int:id>/', views.delete_application, name='delete_application'),

    # Skill Edit and Delete
    path('edit-skill/<int:id>/', views.edit_skill, name='edit_skill'),
    path('delete-skill/<int:id>/', views.delete_skill, name='delete_skill'),

    # Application Skill Edit and Delete
    path('edit-application-skill/<int:id>/', views.edit_application_skill, name='edit_application_skill'),
    path('delete-application-skill/<int:id>/', views.delete_application_skill, name='delete_application_skill'),

    # Authentication
    path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    # Dashboards
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('user-dashboard/', views.user_dashboard, name='user_dashboard'),

]
