from django import forms
from django.forms import inlineformset_factory

from .models import Articulo, Factura, DetalleFactura, Cliente


class ArticuloForm(forms.ModelForm):
    class Meta:
        model = Articulo
        # Campos que verá el usuario:
        fields = ['nombre', 'descripcion', 'stock', 'precio_venta']
        labels = {
            'nombre': 'Nombre del artículo',
            'descripcion': 'Descripción',
            'stock': 'Cantidad',
            'precio_venta': 'Precio unitario',
        }

    def save(self, commit=True):
        """Generamos un código automático para el artículo."""
        articulo = super().save(commit=False)
        if not articulo.codigo:
            last = Articulo.objects.order_by('-id').first()
            next_id = (last.id + 1) if last else 1
            articulo.codigo = f"A{next_id:05d}"
        if commit:
            articulo.save()
        return articulo


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['nombre', 'telefono']
        labels = {
            'nombre': 'Nombre del cliente',
            'telefono': 'Teléfono',
        }


class DetalleFacturaForm(forms.ModelForm):
    class Meta:
        model = DetalleFactura
        fields = ['articulo', 'cantidad', 'precio_unitario']
        labels = {
            'articulo': 'Artículo',
            'cantidad': 'Cantidad',
            'precio_unitario': 'Precio unitario',
        }


DetalleFacturaFormSet = inlineformset_factory(
    Factura,
    DetalleFactura,
    form=DetalleFacturaForm,
    extra=3,          # 3 filas de artículos por defecto
    can_delete=False,
)
