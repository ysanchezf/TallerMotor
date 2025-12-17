from django.urls import path
from . import views

app_name = 'facturacion'

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    
    # Artículos
    path('articulos/', views.articulos_list, name='articulos_list'),
    path('articulos/nuevo/', views.articulos_create, name='articulos_create'),
    path('articulos/<int:pk>/', views.articulos_delete, name='articulos_delete'),
    path('articulos/<int:pk>/editar/', views.articulos_update, name='articulos_update'),
    
    # Clientes
    path('clientes/', views.clientes_list, name='clientes_list'),
    path('clientes/nuevo/', views.clientes_create, name='clientes_create'),
    path('clientes/<int:pk>/', views.clientes_delete, name='clientes_delete'),
    path('clientes/<int:pk>/editar/', views.clientes_update, name='clientes_update'),
    
    # Facturas
    path('facturas/', views.facturas_list, name='facturas_list'),
    path('facturas/nueva/', views.factura_create, name='factura_create'),
    path('facturas/<int:pk>/', views.factura_detail, name='factura_detail'),
    path('facturas/<int:pk>/anular/', views.factura_anular, name='factura_anular'),
    
    # Categorías
    path('categorias/', views.categorias_list, name='categorias_list'),
    
    # Reportes
    path('reportes/', views.reportes, name='reportes'),
    
    # API endpoints
    path('api/articulo/<int:pk>/precio/', views.api_articulo_precio, name='api_articulo_precio'),
]