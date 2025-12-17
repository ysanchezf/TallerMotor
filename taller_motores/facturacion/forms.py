from django import forms
from django.forms import inlineformset_factory

from .models import (
    Articulo,
    Categoria,
    Cliente,
    DetalleFactura,
    Factura,
    MovimientoInventario,
    Proveedor,
)


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ["nombre", "rnc", "telefono", "direccion", "email", "activo"]


class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ["nombre", "descripcion", "activo"]


class ProveedorForm(forms.ModelForm):
    class Meta:
        model = Proveedor
        fields = ["nombre", "rnc", "telefono", "email", "direccion", "activo"]


class ArticuloForm(forms.ModelForm):
    class Meta:
        model = Articulo
        fields = [
            "codigo",
            "nombre",
            "descripcion",
            "categoria",
            "proveedor",
            "costo",
            "precio",
            "stock",
            "stock_minimo",
            "activo",
        ]


class FacturaForm(forms.ModelForm):
    class Meta:
        model = Factura
        fields = [
            "numero",
            "fecha",
            "cliente",
            "observaciones",
            "descuento",
        ]
        widgets = {
            "fecha": forms.DateInput(attrs={"type": "date"}),
            "observaciones": forms.Textarea(attrs={"rows": 3}),
        }


class DetalleFacturaForm(forms.ModelForm):
    class Meta:
        model = DetalleFactura
        fields = ["articulo", "cantidad", "precio", "descuento_linea"]
        widgets = {
            "cantidad": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "precio": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "descuento_linea": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
        }


DetalleFacturaFormSet = inlineformset_factory(
    Factura,
    DetalleFactura,
    form=DetalleFacturaForm,
    extra=1,
    can_delete=True,
)


class BusquedaArticuloForm(forms.Form):
    q = forms.CharField(
        required=False,
        label="Buscar",
        widget=forms.TextInput(attrs={"placeholder": "Código, nombre o descripción"}),
    )
    solo_activos = forms.BooleanField(required=False, initial=True, label="Solo activos")


class MovimientoInventarioForm(forms.ModelForm):
    class Meta:
        model = MovimientoInventario
        fields = [
            "articulo",
            "tipo",
            "cantidad",
            "referencia",
            "comentario",
        ]
        widgets = {
            "cantidad": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
            "comentario": forms.Textarea(attrs={"rows": 2}),
        }


class ReporteForm(forms.Form):
    fecha_desde = forms.DateField(
        required=False, widget=forms.DateInput(attrs={"type": "date"}), label="Desde"
    )
    fecha_hasta = forms.DateField(
        required=False, widget=forms.DateInput(attrs={"type": "date"}), label="Hasta"
    )
    cliente = forms.ModelChoiceField(
        required=False, queryset=Cliente.objects.all(), empty_label="Todos"
    )
    estado = forms.ChoiceField(
        required=False,
        choices=[("", "Todos")] + list(Factura.ESTADO_CHOICES),
        label="Estado",
    )
    incluir_anuladas = forms.BooleanField(required=False, initial=False, label="Incluir anuladas")


def _normalize_dates(cleaned_data):
    desde = cleaned_data.get("fecha_desde")
    hasta = cleaned_data.get("fecha_hasta")
    if desde and hasta and desde > hasta:
        cleaned_data["fecha_desde"], cleaned_data["fecha_hasta"] = hasta, desde
    return cleaned_data


class ReporteForm(forms.Form):
    fecha_desde = forms.DateField(
        required=False, widget=forms.DateInput(attrs={"type": "date"}), label="Desde"
    )
    fecha_hasta = forms.DateField(
        required=False, widget=forms.DateInput(attrs={"type": "date"}), label="Hasta"
    )
    cliente = forms.ModelChoiceField(
        required=False, queryset=Cliente.objects.all(), empty_label="Todos"
    )
    estado = forms.ChoiceField(
        required=False,
        choices=[("", "Todos")] + list(Factura.ESTADO_CHOICES),
        label="Estado",
    )
    incluir_anuladas = forms.BooleanField(required=False, initial=False, label="Incluir anuladas")

    def clean(self):
        cleaned = super().clean()
        return _normalize_dates(cleaned)
