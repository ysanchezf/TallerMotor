from django.db import models
from django.utils import timezone


class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True, null=True)
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Proveedor(models.Model):
    nombre = models.CharField(max_length=150, unique=True)
    rnc = models.CharField(max_length=20, blank=True, null=True)
    telefono = models.CharField(max_length=30, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    direccion = models.TextField(blank=True, null=True)
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Cliente(models.Model):
    nombre = models.CharField(max_length=150)
    rnc = models.CharField(max_length=20, blank=True, null=True)
    telefono = models.CharField(max_length=30, blank=True, null=True)
    direccion = models.TextField(blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    activo = models.BooleanField(default=True)

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre


class Articulo(models.Model):
    codigo = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True, null=True)

    categoria = models.ForeignKey(
        Categoria, on_delete=models.SET_NULL, blank=True, null=True, related_name="articulos"
    )
    proveedor = models.ForeignKey(
        Proveedor, on_delete=models.SET_NULL, blank=True, null=True, related_name="articulos"
    )

    costo = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    precio = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    stock = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    stock_minimo = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    activo = models.BooleanField(default=True)
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["nombre"]

    def __str__(self):
        return f"{self.codigo} - {self.nombre}"


class Factura(models.Model):
    ESTADO_CHOICES = (
        ("BORRADOR", "Borrador"),
        ("EMITIDA", "Emitida"),
        ("ANULADA", "Anulada"),
    )

    numero = models.CharField(max_length=50, unique=True)
    fecha = models.DateField(default=timezone.now)
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, related_name="facturas")

    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default="EMITIDA")

    subtotal = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    descuento = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    itbis = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=14, decimal_places=2, default=0)

    observaciones = models.TextField(blank=True, null=True)

    anulada = models.BooleanField(default=False)
    anulada_por = models.CharField(max_length=150, blank=True, null=True)
    anulada_en = models.DateTimeField(blank=True, null=True)
    motivo_anulacion = models.TextField(blank=True, null=True)

    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-fecha", "-id"]

    def __str__(self):
        return self.numero


class DetalleFactura(models.Model):
    factura = models.ForeignKey(Factura, on_delete=models.CASCADE, related_name="detalles")
    articulo = models.ForeignKey(Articulo, on_delete=models.PROTECT, related_name="detalles_factura")

    cantidad = models.DecimalField(max_digits=12, decimal_places=2, default=1)
    precio = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    descuento_linea = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    total = models.DecimalField(max_digits=14, decimal_places=2, default=0)

    def __str__(self):
        return f"{self.factura.numero} - {self.articulo.nombre}"


class MovimientoInventario(models.Model):
    TIPO_CHOICES = (
        ("ENTRADA", "Entrada"),
        ("SALIDA", "Salida"),
        ("AJUSTE", "Ajuste"),
        ("DEVOLUCION", "Devolución"),
    )

    articulo = models.ForeignKey(Articulo, on_delete=models.PROTECT, related_name="movimientos")
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    cantidad = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    stock_anterior = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    stock_nuevo = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    referencia = models.CharField(max_length=100, blank=True, null=True)  # ejemplo: FACT-0001
    comentario = models.TextField(blank=True, null=True)

    creado = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creado", "-id"]

    def __str__(self):
        return f"{self.tipo} - {self.articulo} - {self.cantidad}"
