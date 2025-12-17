from decimal import Decimal
from uuid import uuid4

from django.contrib import messages
from django.db import transaction
from django.db.models import Q, Sum
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone

from .forms import (
    ArticuloForm,
    BusquedaArticuloForm,
    CategoriaForm,
    ClienteForm,
    DetalleFacturaFormSet,
    FacturaForm,
    MovimientoInventarioForm,
    ProveedorForm,
    ReporteForm,
)
from .models import (
    Articulo,
    Categoria,
    Cliente,
    DetalleFactura,
    Factura,
    MovimientoInventario,
    Proveedor,
)


def dashboard(request):
    return render(request, "facturacion/dashboard.html")


# -------------------------
# CLIENTES
# -------------------------
def clientes_list(request):
    qs = Cliente.objects.all().order_by("nombre")
    return render(request, "facturacion/clientes_list.html", {"clientes": qs})


def clientes_create(request):
    if request.method == "POST":
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Cliente creado.")
            return redirect("clientes_list")
    else:
        form = ClienteForm()
    return render(request, "facturacion/clientes_form.html", {"form": form})


def clientes_update(request, pk):
    obj = get_object_or_404(Cliente, pk=pk)
    if request.method == "POST":
        form = ClienteForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, "Cliente actualizado.")
            return redirect("clientes_list")
    else:
        form = ClienteForm(instance=obj)
    return render(request, "facturacion/clientes_form.html", {"form": form, "obj": obj})


def clientes_delete(request, pk):
    obj = get_object_or_404(Cliente, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Cliente eliminado.")
        return redirect("clientes_list")
    return render(request, "facturacion/confirm_delete.html", {"obj": obj, "back": "clientes_list"})


# -------------------------
# CATEGORIAS
# -------------------------
def categorias_list(request):
    qs = Categoria.objects.all().order_by("nombre")
    return render(request, "facturacion/categorias_list.html", {"categorias": qs})


def categorias_create(request):
    if request.method == "POST":
        form = CategoriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Categoría creada.")
            return redirect("categorias_list")
    else:
        form = CategoriaForm()
    return render(request, "facturacion/categorias_form.html", {"form": form})


def categorias_update(request, pk):
    obj = get_object_or_404(Categoria, pk=pk)
    if request.method == "POST":
        form = CategoriaForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, "Categoría actualizada.")
            return redirect("categorias_list")
    else:
        form = CategoriaForm(instance=obj)
    return render(request, "facturacion/categorias_form.html", {"form": form, "obj": obj})


def categorias_delete(request, pk):
    obj = get_object_or_404(Categoria, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Categoría eliminada.")
        return redirect("categorias_list")
    return render(request, "facturacion/confirm_delete.html", {"obj": obj, "back": "categorias_list"})


# -------------------------
# PROVEEDORES
# -------------------------
def proveedores_list(request):
    qs = Proveedor.objects.all().order_by("nombre")
    return render(request, "facturacion/proveedores_list.html", {"proveedores": qs})


def proveedores_create(request):
    if request.method == "POST":
        form = ProveedorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Proveedor creado.")
            return redirect("proveedores_list")
    else:
        form = ProveedorForm()
    return render(request, "facturacion/proveedores_form.html", {"form": form})


def proveedores_update(request, pk):
    obj = get_object_or_404(Proveedor, pk=pk)
    if request.method == "POST":
        form = ProveedorForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, "Proveedor actualizado.")
            return redirect("proveedores_list")
    else:
        form = ProveedorForm(instance=obj)
    return render(request, "facturacion/proveedores_form.html", {"form": form, "obj": obj})


def proveedores_delete(request, pk):
    obj = get_object_or_404(Proveedor, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Proveedor eliminado.")
        return redirect("proveedores_list")
    return render(request, "facturacion/confirm_delete.html", {"obj": obj, "back": "proveedores_list"})


# -------------------------
# ARTICULOS
# -------------------------
def articulos_list(request):
    form = BusquedaArticuloForm(request.GET or None)
    qs = Articulo.objects.all().select_related("categoria", "proveedor").order_by("nombre")
    if form.is_valid():
        q = form.cleaned_data.get("q") or ""
        solo_activos = form.cleaned_data.get("solo_activos")
        if q:
            qs = qs.filter(Q(codigo__icontains=q) | Q(nombre__icontains=q) | Q(descripcion__icontains=q))
        if solo_activos:
            qs = qs.filter(activo=True)
    return render(request, "facturacion/articulos_list.html", {"articulos": qs, "form": form})


def articulos_create(request):
    if request.method == "POST":
        form = ArticuloForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Artículo creado.")
            return redirect("articulos_list")
    else:
        form = ArticuloForm()
    return render(request, "facturacion/articulos_form.html", {"form": form})


def articulos_update(request, pk):
    obj = get_object_or_404(Articulo, pk=pk)
    if request.method == "POST":
        form = ArticuloForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, "Artículo actualizado.")
            return redirect("articulos_list")
    else:
        form = ArticuloForm(instance=obj)
    return render(request, "facturacion/articulos_form.html", {"form": form, "obj": obj})


def articulos_delete(request, pk):
    obj = get_object_or_404(Articulo, pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Artículo eliminado.")
        return redirect("articulos_list")
    return render(request, "facturacion/confirm_delete.html", {"obj": obj, "back": "articulos_list"})


# -------------------------
# MOVIMIENTOS INVENTARIO
# -------------------------
def inventario_movimientos(request):
    qs = MovimientoInventario.objects.select_related("articulo").order_by("-creado")
    return render(request, "facturacion/movimientos_list.html", {"movimientos": qs})


@transaction.atomic
def inventario_movimiento_create(request):
    if request.method == "POST":
        form = MovimientoInventarioForm(request.POST)
        if form.is_valid():
            mov = form.save(commit=False)
            art = mov.articulo

            stock_anterior = art.stock
            cantidad = mov.cantidad or Decimal("0")

            if mov.tipo == "ENTRADA":
                stock_nuevo = stock_anterior + cantidad
            elif mov.tipo == "SALIDA":
                stock_nuevo = stock_anterior - cantidad
            elif mov.tipo == "DEVOLUCION":
                stock_nuevo = stock_anterior + cantidad
            else:  # AJUSTE
                stock_nuevo = stock_anterior + cantidad

            mov.stock_anterior = stock_anterior
            mov.stock_nuevo = stock_nuevo

            art.stock = stock_nuevo
            art.save(update_fields=["stock", "actualizado"])

            mov.save()
            messages.success(request, "Movimiento registrado.")
            return redirect("inventario_movimientos")
    else:
        form = MovimientoInventarioForm()
    return render(request, "facturacion/movimiento_form.html", {"form": form})


# -------------------------
# FACTURAS
# -------------------------
def facturas_list(request):
    qs = Factura.objects.select_related("cliente").order_by("-fecha", "-id")
    return render(request, "facturacion/facturas_list.html", {"facturas": qs})


def _recalcular_factura(factura: Factura):
    detalles = factura.detalles.all()

    subtotal = Decimal("0")
    descuento_lineas = Decimal("0")
    for d in detalles:
        linea_bruta = (d.cantidad or Decimal("0")) * (d.precio or Decimal("0"))
        desc = d.descuento_linea or Decimal("0")
        descuento_lineas += desc
        subtotal += (linea_bruta - desc)

    descuento_cabecera = factura.descuento or Decimal("0")
    base = subtotal - descuento_cabecera
    if base < 0:
        base = Decimal("0")

    # ITBIS 18% (puedes parametrizar)
    itbis = (base * Decimal("0.18")).quantize(Decimal("0.01"))
    total = (base + itbis).quantize(Decimal("0.01"))

    factura.subtotal = subtotal.quantize(Decimal("0.01"))
    factura.itbis = itbis
    factura.total = total
    factura.save(update_fields=["subtotal", "itbis", "total", "actualizado"])


@transaction.atomic
def factura_create(request):
    """
    Crea una factura con form + formset.
    Genera numero temporal único si se deja vacío o si choca.
    """
    if request.method == "POST":
        form = FacturaForm(request.POST)
        formset = DetalleFacturaFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            factura = form.save(commit=False)

            if not factura.numero:
                factura.numero = f"TMP-{uuid4().hex[:10].upper()}"

            # Si por alguna razón choca con unique, regeneramos:
            while Factura.objects.filter(numero=factura.numero).exists():
                factura.numero = f"TMP-{uuid4().hex[:10].upper()}"

            factura.estado = "EMITIDA"
            factura.anulada = False
            factura.save()

            detalles = formset.save(commit=False)
            for d in detalles:
                d.factura = factura
                linea_bruta = (d.cantidad or Decimal("0")) * (d.precio or Decimal("0"))
                desc = d.descuento_linea or Decimal("0")
                d.total = (linea_bruta - desc).quantize(Decimal("0.01"))
                d.save()

                # salida inventario
                art = d.articulo
                stock_anterior = art.stock
                stock_nuevo = stock_anterior - (d.cantidad or Decimal("0"))
                art.stock = stock_nuevo
                art.save(update_fields=["stock", "actualizado"])

                MovimientoInventario.objects.create(
                    articulo=art,
                    tipo="SALIDA",
                    cantidad=d.cantidad or Decimal("0"),
                    stock_anterior=stock_anterior,
                    stock_nuevo=stock_nuevo,
                    referencia=factura.numero,
                    comentario="Salida por factura",
                )

            for obj in formset.deleted_objects:
                obj.delete()

            _recalcular_factura(factura)
            messages.success(request, f"Factura {factura.numero} creada.")
            return redirect("factura_detail", pk=factura.pk)
    else:
        form = FacturaForm()
        formset = DetalleFacturaFormSet()
    return render(
        request,
        "facturacion/factura_form.html",
        {"form": form, "formset": formset},
    )


def factura_detail(request, pk):
    factura = get_object_or_404(
        Factura.objects.select_related("cliente").prefetch_related("detalles__articulo"),
        pk=pk,
    )
    return render(request, "facturacion/factura_detail.html", {"factura": factura})


@transaction.atomic
def factura_update(request, pk):
    factura = get_object_or_404(Factura, pk=pk)
    if factura.estado == "ANULADA" or factura.anulada:
        messages.warning(request, "No se puede editar una factura anulada.")
        return redirect("factura_detail", pk=factura.pk)

    if request.method == "POST":
        form = FacturaForm(request.POST, instance=factura)
        formset = DetalleFacturaFormSet(request.POST, instance=factura)
        if form.is_valid() and formset.is_valid():
            factura = form.save()

            # Revertir inventario de detalles existentes (antes de guardar nuevos)
            for det in factura.detalles.select_related("articulo").all():
                art = det.articulo
                stock_anterior = art.stock
                stock_nuevo = stock_anterior + (det.cantidad or Decimal("0"))
                art.stock = stock_nuevo
                art.save(update_fields=["stock", "actualizado"])

                MovimientoInventario.objects.create(
                    articulo=art,
                    tipo="DEVOLUCION",
                    cantidad=det.cantidad or Decimal("0"),
                    stock_anterior=stock_anterior,
                    stock_nuevo=stock_nuevo,
                    referencia=factura.numero,
                    comentario="Devolución por edición de factura",
                )

            # Borrar detalles anteriores y recrear desde formset
            factura.detalles.all().delete()

            detalles = formset.save(commit=False)
            for d in detalles:
                d.factura = factura
                linea_bruta = (d.cantidad or Decimal("0")) * (d.precio or Decimal("0"))
                desc = d.descuento_linea or Decimal("0")
                d.total = (linea_bruta - desc).quantize(Decimal("0.01"))
                d.save()

                # salida inventario
                art = d.articulo
                stock_anterior = art.stock
                stock_nuevo = stock_anterior - (d.cantidad or Decimal("0"))
                art.stock = stock_nuevo
                art.save(update_fields=["stock", "actualizado"])

                MovimientoInventario.objects.create(
                    articulo=art,
                    tipo="SALIDA",
                    cantidad=d.cantidad or Decimal("0"),
                    stock_anterior=stock_anterior,
                    stock_nuevo=stock_nuevo,
                    referencia=factura.numero,
                    comentario="Salida por actualización de factura",
                )

            _recalcular_factura(factura)
            messages.success(request, f"Factura {factura.numero} actualizada.")
            return redirect("factura_detail", pk=factura.pk)
    else:
        form = FacturaForm(instance=factura)
        formset = DetalleFacturaFormSet(instance=factura)

    return render(
        request,
        "facturacion/factura_form.html",
        {"form": form, "formset": formset, "obj": factura},
    )


@transaction.atomic
def factura_anular(request, pk):
    factura = get_object_or_404(Factura, pk=pk)
    if request.method != "POST":
        return render(request, "facturacion/confirm_delete.html", {"obj": factura, "back": "facturas_list"})

    if factura.estado == "ANULADA" or factura.anulada:
        messages.info(request, "La factura ya estaba anulada.")
        return redirect("factura_detail", pk=factura.pk)

    # devolver inventario
    for det in factura.detalles.select_related("articulo").all():
        art = det.articulo
        stock_anterior = art.stock
        stock_nuevo = stock_anterior + (det.cantidad or Decimal("0"))
        art.stock = stock_nuevo
        art.save(update_fields=["stock", "actualizado"])

        MovimientoInventario.objects.create(
            articulo=art,
            tipo="DEVOLUCION",
            cantidad=det.cantidad or Decimal("0"),
            stock_anterior=stock_anterior,
            stock_nuevo=stock_nuevo,
            referencia=factura.numero,
            comentario="Devolución por anulación de factura",
        )

    factura.estado = "ANULADA"
    factura.anulada = True
    factura.anulada_en = timezone.now()
    factura.anulada_por = request.user.get_username() if getattr(request, "user", None) and request.user.is_authenticated else None
    factura.motivo_anulacion = request.POST.get("motivo_anulacion") or "Anulada"
    factura.save(update_fields=["estado", "anulada", "anulada_en", "anulada_por", "motivo_anulacion", "actualizado"])

    messages.success(request, f"Factura {factura.numero} anulada.")
    return redirect("factura_detail", pk=factura.pk)


# -------------------------
# REPORTES
# -------------------------
def reportes(request):
    form = ReporteForm(request.GET or None)
    qs = Factura.objects.select_related("cliente").prefetch_related("detalles").all()

    if form.is_valid():
        desde = form.cleaned_data.get("fecha_desde")
        hasta = form.cleaned_data.get("fecha_hasta")
        cliente = form.cleaned_data.get("cliente")
        estado = form.cleaned_data.get("estado")
        incluir_anuladas = form.cleaned_data.get("incluir_anuladas")

        if desde:
            qs = qs.filter(fecha__gte=desde)
        if hasta:
            qs = qs.filter(fecha__lte=hasta)
        if cliente:
            qs = qs.filter(cliente=cliente)
        if estado:
            qs = qs.filter(estado=estado)
        if not incluir_anuladas:
            qs = qs.exclude(estado="ANULADA").exclude(anulada=True)

    totales = qs.aggregate(
        total=Sum("total"),
        subtotal=Sum("subtotal"),
        itbis=Sum("itbis"),
        descuento=Sum("descuento"),
    )

    return render(
        request,
        "facturacion/reportes.html",
        {"form": form, "facturas": qs.order_by("-fecha", "-id"), "totales": totales},
    )


def reporte_detalle(request, pk):
    factura = get_object_or_404(
        Factura.objects.select_related("cliente").prefetch_related("detalles__articulo"),
        pk=pk,
    )
    return render(request, "facturacion/reporte_detalle.html", {"factura": factura})


# -------------------------
# EXPORTS (CSV simple)
# -------------------------
def export_facturas_csv(request):
    qs = Factura.objects.select_related("cliente").order_by("-fecha", "-id")

    lines = ["numero,fecha,cliente,subtotal,descuento,itbis,total,estado"]
    for f in qs:
        cliente = (f.cliente.nombre or "").replace(",", " ")
        lines.append(
            f"{f.numero},{f.fecha},{cliente},{f.subtotal},{f.descuento},{f.itbis},{f.total},{f.estado}"
        )

    content = "\n".join(lines)
    response = HttpResponse(content, content_type="text/csv; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="facturas.csv"'
    return response

def api_articulo_precio(request, pk):
    if request.method != "GET":
        return JsonResponse({"detail": "Method not allowed"}, status=405)

    articulo = get_object_or_404(Articulo, pk=pk)

    # Devolver strings evita problemas con Decimal en JSON
    return JsonResponse(
        {
            "id": articulo.id,
            "codigo": articulo.codigo,
            "nombre": articulo.nombre,
            "precio": str(articulo.precio),
            "costo": str(articulo.costo),
            "stock": str(articulo.stock),
        }
    )
