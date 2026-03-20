from django.contrib import admin
from vehicles.models import Vehicle, VehicleType, VehicleBrand


@admin.register(VehicleType)
class VehicleTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'created_at']
    search_fields = ['name', 'description']


@admin.register(VehicleBrand)
class VehicleBrandAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'created_at']
    search_fields = ['name', 'description']


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ['vehicle_type', 'vehicle_brand', 'owner',
                    'license_plate', 'color', 'created_at']
    search_fields = ['owner',
                     'license_plate', 'color']
    list_filter = ['vehicle_type', 'vehicle_brand']
