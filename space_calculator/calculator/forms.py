from django import forms
from .models import OrbitCalculationRequest, PayloadCalculationRequest

class OrbitCalculationForm(forms.ModelForm):
    class Meta:
        model = OrbitCalculationRequest
        fields = ['celestial_body', 'orbit_height', 'comment']
        widgets = {
            'celestial_body': forms.Select(attrs={'class': 'form-select'}),
            'orbit_height': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Высота в метрах',
                'min': 0
            }),
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Ваш комментарий (необязательно)'
            }),
        }
        labels = {
            'celestial_body': 'Небесное тело',
            'orbit_height': 'Высота орбиты над поверхностью (м)',
            'comment': 'Комментарий',
        }

class PayloadCalculationForm(forms.ModelForm):
    class Meta:
        model = PayloadCalculationRequest
        fields = ['launch_vehicle', 'latitude', 'comment']
        widgets = {
            'launch_vehicle': forms.Select(attrs={'class': 'form-select'}),
            'latitude': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Широта в градусах',
                'min': -90,
                'max': 90,
                'step': '0.000001'
            }),
            'comment': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Ваш комментарий (необязательно)'
            }),
        }
        labels = {
            'launch_vehicle': 'Ракета-носитель',
            'latitude': 'Широта космодрома (градусы)',
            'comment': 'Комментарий',
        }