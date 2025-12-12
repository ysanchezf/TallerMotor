from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.utils import timezone
import uuid  # <-- IMPORTANTE para generar números temporales únicos

from .models import Articulo, Factura, DetalleFactura, MovimientoInventario, Cliente
from .forms import ArticuloForm, ClienteForm, DetalleFacturaFormSet


@login_required
def dashboard(request):
    total_articulos = Articulo.objects.count()
    total_facturas = Factura.objects.count()
    facturas_recientes = Factura.objects.order_by('-fecha')[:5]
    return render(request, 'facturacion/dashboard.html', {
        'total_articulos': total_articulos,
        'total_facturas': total_facturas,
        'facturas_recientes': facturas_recientes,
    })


# --------- ARTÍCULOS ---------

@login_required
def articulos_list(request):
    articulos = Articulo.objects.all().order_by('nombre')
    return render(request, 'facturacion/articulos_list.html', {'articulos': articulos})


@login_required
def articulo_create(request):
    if request.method == 'POST':
        form = ArticuloForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Artículo creado correctamente.')
            return redirect('facturacion:articulos_list')
    else:
        form = ArticuloForm()
    return render(request, 'facturacion/articulo_form.html', {'form': form})


@login_required
def articulo_update(request, pk):
    articulo = get_object_or_404(Articulo, pk=pk)
    if request.method == 'POST':
        form = ArticuloForm(request.POST, instance=articulo)
        if form.is_valid():
            form.save()
            messages.success(request, 'Artículo actualizado correctamente.')
            return redirect('facturacion:articulos_list')
    else:
        form = ArticuloForm(instance=articulo)
    return render(request, 'facturacion/articulo_form.html', {'form': form})


# --------- FACTURAS ---------

@login_required
def facturas_list(request):
    facturas = Factura.objects.order_by('-fecha')
    return render(request, 'facturacion/facturas_list.html', {'facturas': facturas})


@login_required
@transaction.atomic
def factura_create(request):
    if request.method == 'POST':
        cliente_form = ClienteForm(request.POST, prefix='cliente')

        # Creamos factura temporal con número único
        temp_numero = f"TEMP-{uuid.uuid4().hex}"
        factura = Factura(fecha=timezone.now(), usuario=request.user, numero=temp_numero)
        factura.save()

        formset = DetalleFacturaFormSet(request.POST, instance=factura)

        if cliente_form.is_valid() and formset.is_valid():
            cliente = cliente_form.save()
            factura.cliente = cliente
            # Número definitivo usando el ID
            factura.numero = f"F{factura.id:05d}"
            factura.save()

            for form in formset:
                if form.cleaned_data:
                    detalle = form.save(commit=False)
                    articulo = detalle.articulo

                    # Validar stock
                    if articulo.stock < detalle.cantidad:
                        transaction.set_rollback(True)
                        messages.error(
                            request,
                            f"Stock insuficiente para {articulo.nombre}. Disponible: {articulo.stock}"
                        )
                        factura.delete()
                        return redirect('facturacion:factura_create')

                    # Actualizar stock
                    articulo.stock -= detalle.cantidad
                    articulo.save()

                    detalle.factura = factura
                    detalle.save()

                    # Registrar movimiento
                    MovimientoInventario.objects.create(
                        articulo=articulo,
                        tipo='SALIDA',
                        cantidad=detalle.cantidad,
                        usuario=request.user,
                        nota=f"Venta en factura {factura.numero}"
                    )

            factura.recalcular_total()
            messages.success(request, f'Factura {factura.numero} creada correctamente.')
            return redirect('facturacion:factura_detalle', pk=factura.pk)
        else:
            # Si hay errores, eliminamos la factura temporal
            factura.delete()

    else:
        cliente_form = ClienteForm(prefix='cliente')

        # Factura temporal para el formset, con número único
        temp_numero = f"TEMP-{uuid.uuid4().hex}"
        factura = Factura(fecha=timezone.now(), usuario=request.user, numero=temp_numero)
        factura.save()

        formset = DetalleFacturaFormSet(instance=factura)

    return render(request, 'facturacion/factura_form.html', {
        'cliente_form': cliente_form,
        'formset': formset,
    })


@login_required
def factura_detalle(request, pk):
    factura = get_object_or_404(Factura, pk=pk)
    return render(request, 'facturacion/factura_detalle.html', {'factura': factura})


@login_required
@transaction.atomic
def factura_anular(request, pk):
    """
    Anula una factura:
    - Devuelve al stock las cantidades de cada artículo.
    - Registra un movimiento de inventario de ENTRADA.
    - Elimina la factura (puedes cambiar esto por un campo 'anulada' si lo tienes).
    """
    factura = get_object_or_404(Factura, pk=pk)

    # Obtenemos los detalles de la factura
    detalles = DetalleFactura.objects.filter(factura=factura)

    # Revertir stock y registrar movimiento de inventario
    for detalle in detalles:
        articulo = detalle.articulo
        articulo.stock += detalle.cantidad
        articulo.save()

        MovimientoInventario.objects.create(
            articulo=articulo,
            tipo='ENTRADA',  # Asegúrate de que este valor exista en tus choices
            cantidad=detalle.cantidad,
            usuario=request.user,
            nota=f"Anulación de factura {factura.numero}"
        )

    numero = factura.numero
    factura.delete()

    messages.success(request, f'Factura {numero} anulada correctamente.')
    return redirect('facturacion:facturas_list')
