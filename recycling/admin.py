from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import RecyclingActivity

@admin.register(RecyclingActivity)
class RecyclingActivityAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'material_type', 'weight_grams', 'points_awarded', 'created_at')
    list_filter = ('material_type', 'created_at')
