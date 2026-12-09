from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('dashboard/', views.student_dashboard, name='student_dashboard'),
    path('landlord-dashboard/',views.landlord_dashboard,name='landlord_dashboard'),
    path('admin-dashboard/',views.admin_dashboard,name='admin_dashboard'),

    path('my-properties/',views.my_properties,name='my_properties'),
    path('rental_requests/',views.rental_requests,name='rental_requests'),
    path('landlord_profile/', views.landlord_profile, name='landlord_profile'),
    path('landlord-notifications/', views.landlord_notifications, name='landlord_notifications'),   
    path('notification/read/<int:notification_id>/', views.mark_notification_read, name='mark_notification_read'),        
    path('my-requests/',views.my_requests,name='my_requests'),
    path('logout/', views.logout_view, name='logout'),
]