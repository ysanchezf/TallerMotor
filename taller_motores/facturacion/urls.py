from django.urls import path
from . import views

app_name = 'facturacion'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('articulos/', views.articulos_list, name='articulos_list'),
    path('articulos/nuevo/', views.articulo_create, name='articulo_create'),
    path('articulos/<int:pk>/editar/', views.articulo_update, name='articulo_update'),

    path('facturas/', views.facturas_list, name='facturas_list'),
    path('facturas/nueva/', views.factura_create, name='factura_create'),
    path('facturas/<int:pk>/', views.factura_detalle, name='factura_detalle'),
    path('facturas/<int:pk>/anular/', views.factura_anular, name='factura_anular'),
]
