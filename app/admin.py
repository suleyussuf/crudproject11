from django.contrib import admin
from .models import User

# Register your models here.

class UserAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'mobile_number', 'date_of_birth')
    search_fields = ('name', 'email')
    list_filter = ('date_of_birth',)

admin.site.register(User, UserAdmin)
