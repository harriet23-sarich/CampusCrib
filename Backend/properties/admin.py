from django.contrib import admin
from .models import Property, PropertyImage, PropertyVideo, PropertyRating

admin.site.register(Property)
admin.site.register(PropertyImage)
admin.site.register(PropertyVideo)
admin.site.register(PropertyRating)


