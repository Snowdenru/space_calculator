from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import OrbitCalculationRequest, PayloadCalculationRequest, CelestialBody, LaunchVehicle
from .forms import OrbitCalculationForm, PayloadCalculationForm
from .services import calculate_orbital_speed, calculate_payload

def index(request):
    """Главная страница"""
    return render(request, 'index.html')

@login_required
def orbit_calculation(request):
    """Расчет орбитальной скорости"""
    if request.method == 'POST':
        form = OrbitCalculationForm(request.POST)
        if form.is_valid():
            calculation_request = form.save(commit=False)
            calculation_request.user = request.user
            
            try:
                # Выполняем расчет
                speed = calculate_orbital_speed(
                    calculation_request.celestial_body,
                    calculation_request.orbit_height
                )
                calculation_request.calculated_speed = speed
                calculation_request.status = 'completed'
                calculation_request.save()
                
                messages.success(request, f'Расчет выполнен успешно! Орбитальная скорость: {speed} м/с')
                return redirect('calculator:orbit_calculation')
                
            except Exception as e:
                calculation_request.status = 'error'
                calculation_request.save()
                messages.error(request, f'Ошибка расчета: {str(e)}')
    else:
        form = OrbitCalculationForm()
    
    celestial_bodies = CelestialBody.objects.all()
    return render(request, 'orbit_calculation.html', {
        'form': form,
        'celestial_bodies': celestial_bodies
    })

@login_required
def payload_calculation(request):
    """Расчет полезной нагрузки"""
    if request.method == 'POST':
        form = PayloadCalculationForm(request.POST)
        if form.is_valid():
            calculation_request = form.save(commit=False)
            calculation_request.user = request.user
            
            try:
                # Выполняем расчет
                payload = calculate_payload(
                    calculation_request.launch_vehicle,
                    calculation_request.latitude
                )
                calculation_request.calculated_payload = payload
                calculation_request.status = 'completed'
                calculation_request.save()
                
                messages.success(request, f'Расчет выполнен успешно! Полезная нагрузка на ГСО: {payload} кг')
                return redirect('calculator:payload_calculation')
                
            except Exception as e:
                calculation_request.status = 'error'
                calculation_request.save()
                messages.error(request, f'Ошибка расчета: {str(e)}')
    else:
        form = PayloadCalculationForm()
    
    launch_vehicles = LaunchVehicle.objects.all()
    return render(request, 'payload_calculation.html', {
        'form': form,
        'launch_vehicles': launch_vehicles
    })

@login_required
def request_history(request):
    """История заявок пользователя"""
    orbit_requests = OrbitCalculationRequest.objects.filter(user=request.user)
    payload_requests = PayloadCalculationRequest.objects.filter(user=request.user)
    
    # Объединяем заявки и сортируем по дате
    all_requests = list(orbit_requests) + list(payload_requests)
    all_requests.sort(key=lambda x: x.created_at, reverse=True)
    
    # Фильтрация по типу
    request_type = request.GET.get('type')
    if request_type == 'orbit':
        all_requests = [r for r in all_requests if hasattr(r, 'celestial_body')]
    elif request_type == 'payload':
        all_requests = [r for r in all_requests if hasattr(r, 'launch_vehicle')]
    
    # Фильтрация по статусу
    status_filter = request.GET.get('status')
    if status_filter:
        all_requests = [r for r in all_requests if r.status == status_filter]
    
    return render(request, 'request_history.html', {
        'requests': all_requests,
        'filters': {
            'type': request_type,
            'status': status_filter
        }
    })