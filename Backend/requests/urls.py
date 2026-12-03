from django.urls import path
from . import views


urlpatterns = [

    path('create/<int:property_id>/',views.create_request,name='create_request'),
    path('manage/<int:request_id>/',views.manage_request,name='manage_request'),

]