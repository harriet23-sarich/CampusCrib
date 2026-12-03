from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_property, name='add_property'),
    path('browse/', views.browse_properties, name='browse_properties'),
    path('property/<int:property_id>/', views.property_detail, name='property_detail'),
    path('edit/<int:property_id>/',views.edit_property,name='edit_property'),
    path('delete/<int:property_id>/',views.delete_property,name='delete_property',),
    path('delete-image/<int:image_id>/',views.delete_property_image,name='delete_property_image'),
    path('delete-video/<int:video_id>/',views.delete_property_video,name='delete_property_video'),
    path('rate/<int:property_id>/',views.rate_property,name='rate_property'),
]