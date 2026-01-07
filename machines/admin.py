from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import RVM

@admin.register(RVM)
class RVMAdmin(admin.ModelAdmin):
    list_display = ('id', 'status', 'last_usage')
    list_filter = ('status',)
