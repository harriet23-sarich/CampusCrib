from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('dashboard/', views.student_dashboard, name='student_dashboard'),
    path('landlord-dashboard/',views.landlord_dashboard,name='landlord_dashboard'),
    path('admin-dashboard/',views.admin_dashboard,name='admin_dashboard'),
    path('my-requests/',views.my_requests,name='my_requests'),
    path('logout/', views.logout_view, name='logout'),
]