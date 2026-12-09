from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User
from .models import Notification


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    fieldsets = UserAdmin.fieldsets + (
        (
            'CampusCrib Information',
            {
                'fields': (
                    'role',
                    'phone_number',
                )
            }
        ),
    )

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('recipient', 'message', 'is_read', 'created_at')
    list_filter = ('is_read', 'created_at')
    search_fields = ('recipient__username', 'message')
    ordering = ('-created_at',)