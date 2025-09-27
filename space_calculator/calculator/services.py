import math
from django.conf import settings

def calculate_orbital_speed(celestial_body, orbit_height):
    """
    Расчет орбитальной скорости по формуле: v = sqrt(G * M / r)
    где r = радиус_тела + высота_орбиты
    """
    try:
        G = settings.GRAVITATIONAL_CONSTANT
        M = celestial_body.mass
        R = celestial_body.radius
        r = R + orbit_height
        
        orbital_speed = math.sqrt(G * M / r)
        return round(orbital_speed, 2)
    except Exception as e:
        raise ValueError(f"Ошибка расчета орбитальной скорости: {str(e)}")

def calculate_payload(launch_vehicle, latitude_degrees):
    """
    Расчет полезной нагрузки на ГСО по упрощенной формуле
    """
    try:
        k = settings.PAYLOAD_COEFFICIENT
        payload_gto = launch_vehicle.gto_payload
        
        # Конвертируем градусы в радианы
        latitude_radians = math.radians(latitude_degrees)
        
        # Расчет по формуле: payload_gso = payload_gto * (1 - k * (1 - cos(latitude)))
        payload_gso = payload_gto * (1 - k * (1 - math.cos(latitude_radians)))
        
        return max(0, round(payload_gso, 2))  # Не может быть отрицательной
    except Exception as e:
        raise ValueError(f"Ошибка расчета полезной нагрузки: {str(e)}")