from django.urls import path, include
from rest_framework.routers import DefaultRouter

from vehicles.views \
    import VehicleViewSet, VehicleTypeViewSet, VehicleBrandViewSet


router = DefaultRouter()

router.register('vehicles', VehicleViewSet)
router.register('vehicles/types', VehicleTypeViewSet)
router.register('vehicles/brands', VehicleBrandViewSet)


urlpatterns = [
    path('', include(router.urls))
]
