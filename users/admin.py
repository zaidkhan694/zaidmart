from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, VendorProfile

class MyUserAdmin(UserAdmin):
    # Fields to show when EDITING a user
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Fields', {'fields': ('role', 'phone', 'is_verified')}),
    )

    # Fields to show when CREATING a user
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Custom Fields', {'fields': ('role', 'phone', 'is_verified')}),
    )

    # Optional: show these fields in the main user list table
    list_display = ('username', 'email', 'role', 'phone', 'is_verified', 'is_staff')


admin.site.register(User, MyUserAdmin)
admin.site.register(VendorProfile)
