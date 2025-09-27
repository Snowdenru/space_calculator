from django.core.management.base import BaseCommand
from calculator.models import CelestialBody, LaunchVehicle

class Command(BaseCommand):
    help = 'Load initial data for the application'

    def handle(self, *args, **options):
        # Небесные тела
        celestial_bodies = [
            # Планеты
            {'name': 'Меркурий', 'mass': 3.3011e23, 'radius': 2.4397e6, 'body_type': 'planet'},
            {'name': 'Венера', 'mass': 4.8675e24, 'radius': 6.0518e6, 'body_type': 'planet'},
            {'name': 'Земля', 'mass': 5.9722e24, 'radius': 6.371e6, 'body_type': 'planet'},
            {'name': 'Марс', 'mass': 6.4171e23, 'radius': 3.3895e6, 'body_type': 'planet'},
            {'name': 'Юпитер', 'mass': 1.8982e27, 'radius': 6.9911e7, 'body_type': 'planet'},
            {'name': 'Сатурн', 'mass': 5.6834e26, 'radius': 5.8232e7, 'body_type': 'planet'},
            {'name': 'Уран', 'mass': 8.6810e25, 'radius': 2.5362e7, 'body_type': 'planet'},
            {'name': 'Нептун', 'mass': 1.02413e26, 'radius': 2.4622e7, 'body_type': 'planet'},
            
            # Карликовые планеты
            {'name': 'Плутон', 'mass': 1.303e22, 'radius': 1.1883e6, 'body_type': 'dwarf_planet'},
            {'name': 'Церера', 'mass': 9.393e20, 'radius': 4.696e5, 'body_type': 'dwarf_planet'},
            
            # Спутники
            {'name': 'Луна', 'mass': 7.342e22, 'radius': 1.7374e6, 'body_type': 'moon'},
        ]
        
        for body_data in celestial_bodies:
            body, created = CelestialBody.objects.get_or_create(
                name=body_data['name'],
                defaults=body_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created celestial body: {body.name}'))
        
        # Ракеты-носители
        launch_vehicles = [
            {
                'name': 'Falcon 9',
                'gto_payload': 8300,
                'description': 'Частично многоразовая ракета-носитель компании SpaceX'
            },
            {
                'name': 'Falcon Heavy',
                'gto_payload': 26100,
                'description': 'Сверхтяжелая ракета-носитель компании SpaceX'
            },
            {
                'name': 'Союз-2.1б',
                'gto_payload': 3250,
                'description': 'Российская ракета-носитель среднего класса'
            },
            {
                'name': 'Протон-М',
                'gto_payload': 6300,
                'description': 'Российская тяжелая ракета-носитель'
            },
            {
                'name': 'Ariane 5',
                'gto_payload': 10700,
                'description': 'Европейская тяжелая ракета-носитель'
            },
            {
                'name': 'Delta IV Heavy',
                'gto_payload': 14220,
                'description': 'Американская тяжелая ракета-носитель'
            },
        ]
        
        for vehicle_data in launch_vehicles:
            vehicle, created = LaunchVehicle.objects.get_or_create(
                name=vehicle_data['name'],
                defaults=vehicle_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created launch vehicle: {vehicle.name}'))
        
        self.stdout.write(self.style.SUCCESS('Initial data loaded successfully!'))