from django.contrib import admin
from .models import CelestialBody, LaunchVehicle, OrbitCalculationRequest, PayloadCalculationRequest

@admin.register(CelestialBody)
class CelestialBodyAdmin(admin.ModelAdmin):
    list_display = ['name', 'body_type', 'mass', 'radius']
    list_filter = ['body_type']
    search_fields = ['name']

@admin.register(LaunchVehicle)
class LaunchVehicleAdmin(admin.ModelAdmin):
    list_display = ['name', 'gto_payload']
    search_fields = ['name']

@admin.register(OrbitCalculationRequest)
class OrbitCalculationRequestAdmin(admin.ModelAdmin):
    list_display = ['user', 'celestial_body', 'orbit_height', 'calculated_speed', 'status', 'created_at']
    list_filter = ['status', 'celestial_body']
    readonly_fields = ['created_at']
    actions = ['recalculate']

    def recalculate(self, request, queryset):
        from .services import calculate_orbital_speed
        for calculation in queryset:
            try:
                calculation.calculated_speed = calculate_orbital_speed(
                    calculation.celestial_body,
                    calculation.orbit_height
                )
                calculation.status = 'completed'
                calculation.save()
            except Exception as e:
                calculation.status = 'error'
                calculation.save()
        self.message_user(request, "Перерасчет выполнен")
    recalculate.short_description = "Перерасчет выбранных заявок"

@admin.register(PayloadCalculationRequest)
class PayloadCalculationRequestAdmin(admin.ModelAdmin):
    list_display = ['user', 'launch_vehicle', 'latitude', 'calculated_payload', 'status', 'created_at']
    list_filter = ['status', 'launch_vehicle']
    readonly_fields = ['created_at']
    actions = ['recalculate']

    def recalculate(self, request, queryset):
        from .services import calculate_payload
        for calculation in queryset:
            try:
                calculation.calculated_payload = calculate_payload(
                    calculation.launch_vehicle,
                    calculation.latitude
                )
                calculation.status = 'completed'
                calculation.save()
            except Exception as e:
                calculation.status = 'error'
                calculation.save()
        self.message_user(request, "Перерасчет выполнен")
    recalculate.short_description = "Перерасчет выбранных заявок"