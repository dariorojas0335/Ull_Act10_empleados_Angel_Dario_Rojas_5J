from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from .forms import EmpleadoForm
from .models import Empleado

# Create your views here.
def index(request):
    return render(request, 'empleados/index.html',{
        'empleados':Empleado.objects.all()
    })

def view_empleado(request, empleado_id):
    empleado = Empleado.objects.get(pk=empleado_id)
    return render(request, 'empleados/view_empleado.html', {
        'empleado': empleado
    })

def add(request):
    if request.method == 'POST':
        form = EmpleadoForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            # support different possible id field names from the form
            id_val = data.get('id') or data.get('id_emp') or None

            # build kwargs and only include id if provided
            kwargs = {
                'id': data.get('id'),
                'nombre': data.get('nombre'),
                'ap_p': data.get('ap_p'),
                'ap_m': data.get('ap_m'),
                'direccion': data.get('direccion'),
                'correo': data.get('correo'),
                'puesto': data.get('puesto'),
            }
            if id_val not in (None, ''):
                kwargs['id'] = id_val

            new_empleado = Empleado(**kwargs)
            new_empleado.save()
            return render(request, 'empleados/add.html', {
                'form': EmpleadoForm(),
                'success': True,
                'mensaje': 'Empleado agregado correctamente',
                'new_id': new_empleado.id
            })
    else:
        form = EmpleadoForm()
    return render(request, 'empleados/add.html', {
        'form': EmpleadoForm()
    })

def edit(request, id=None, empleado_id=None):
    # accept either URL kwarg 'id' (from your urls) or 'empleado_id'
    pk = empleado_id or id
    if pk is None:
        return HttpResponseRedirect(reverse('index'))

    if request.method == 'POST':
        empleado = Empleado.objects.get(pk=pk)
        form = EmpleadoForm(request.POST, instance=empleado)
        if form.is_valid():
            form.save()
            return render(request, 'empleados/edit.html', {
                'form': form,
                'success': True,
            })
    else:
        empleado = Empleado.objects.get(pk=pk)
        form = EmpleadoForm(instance=empleado)

    return render(request, 'empleados/edit.html', {
        'form': form
    })

def delete (request,id):
    empleado = Empleado.objects.get(pk=id)
    empleado.delete()
    return HttpResponseRedirect(reverse('index'))