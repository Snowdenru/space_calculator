from django.db import models
from django.contrib.auth.models import User
from django.conf import settings

class CelestialBody(models.Model):
    BODY_TYPES = [
        ('planet', 'Планета'),
        ('dwarf_planet', 'Карликовая планета'),
        ('moon', 'Спутник'),
        ('star', 'Звезда'),
    ]
    
    name = models.CharField(max_length=100, verbose_name="Название")
    mass = models.FloatField(verbose_name="Масса (кг)")
    radius = models.FloatField(verbose_name="Радиус (м)")
    body_type = models.CharField(max_length=20, choices=BODY_TYPES, verbose_name="Тип тела")
    
    class Meta:
        verbose_name = "Небесное тело"
        verbose_name_plural = "Небесные тела"
    
    def __str__(self):
        return self.name

class LaunchVehicle(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название")
    gto_payload = models.FloatField(verbose_name="Полезная нагрузка на ГПО (кг)")
    description = models.TextField(blank=True, verbose_name="Описание")
    
    class Meta:
        verbose_name = "Ракета-носитель"
        verbose_name_plural = "Ракеты-носители"
    
    def __str__(self):
        return self.name

class CalculationRequest(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('processing', 'В обработке'),
        ('completed', 'Завершена'),
        ('error', 'Ошибка'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="Статус")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    comment = models.TextField(blank=True, verbose_name="Комментарий")
    
    class Meta:
        abstract = True
        ordering = ['-created_at']

class OrbitCalculationRequest(CalculationRequest):
    celestial_body = models.ForeignKey(CelestialBody, on_delete=models.CASCADE, verbose_name="Небесное тело")
    orbit_height = models.FloatField(verbose_name="Высота орбиты (м)")
    calculated_speed = models.FloatField(null=True, blank=True, verbose_name="Рассчитанная скорость (м/с)")
    
    class Meta:
        verbose_name = "Заявка на расчет орбиты"
        verbose_name_plural = "Заявки на расчет орбиты"
    
    def __str__(self):
        return f"Расчет орбиты для {self.celestial_body}"

class PayloadCalculationRequest(CalculationRequest):
    launch_vehicle = models.ForeignKey(LaunchVehicle, on_delete=models.CASCADE, verbose_name="Ракета-носитель")
    latitude = models.FloatField(verbose_name="Широта космодрома (градусы)")
    calculated_payload = models.FloatField(null=True, blank=True, verbose_name="Рассчитанная полезная нагрузка (кг)")
    
    class Meta:
        verbose_name = "Заявка на расчет полезной нагрузки"
        verbose_name_plural = "Заявки на расчет полезной нагрузки"
    
    def __str__(self):
        return f"Расчет ПН для {self.launch_vehicle}"