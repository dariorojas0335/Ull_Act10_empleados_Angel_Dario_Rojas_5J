from django import forms
from .models import Empleado

class EmpleadoForm(forms.ModelForm):
    class Meta:
        model = Empleado
        fields = ['id', 'nombre', 'ap_p', 'ap_m', 'direccion', 'correo','puesto']
        labels={
            'id': 'ID Empleado',
            'nombre': 'Nombre',
            'ap_p': 'Apellido Paterno',
            'ap_m': 'Apellido Materno',
            'direccion': 'Dirección',
            'correo': 'Correo Electrónico',
            'puesto': 'Puesto',
        }
        widgets={
            'id': forms.NumberInput(attrs={'class':'form-control'}),
            'nombre': forms.TextInput(attrs={'class':'form-control'}),
            'ap_p': forms.TextInput(attrs={'class':'form-control'}),
            'ap_m': forms.TextInput(attrs={'class':'form-control'}),
            'direccion': forms.TextInput(attrs={'class':'form-control'}),
            'correo': forms.EmailInput(attrs={'class':'form-control'}),
            'puesto': forms.TextInput(attrs={'class':'form-control'}),
        }