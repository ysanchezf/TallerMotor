LANGUAGE_CODE = 'es-es'
TIME_ZONE = 'America/Santo_Domingo'


INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'facturacion',  # <--- agrega esta línea
]


# Configuración de Email para TallerMotor

## 📧 Configurar Envío de Emails

Para que el sistema pueda enviar facturas por email, necesitas configurar el servidor SMTP en `settings.py`.

## Opción 1: Gmail (Recomendado para pruebas)

### Paso 1: Habilitar "Contraseñas de aplicación" en Gmail

1. Ve a tu cuenta de Google: https://myaccount.google.com/
2. Selecciona "Seguridad"
3. Activa la verificación en dos pasos
4. Busca "Contraseñas de aplicaciones"
5. Genera una contraseña para "Correo"
6. Guarda la contraseña generada (16 caracteres)

### Paso 2: Agregar a settings.py

```python
# Configuración de Email - Gmail
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'tu-email@gmail.com'  # Tu email de Gmail
EMAIL_HOST_PASSWORD = 'xxxx xxxx xxxx xxxx'  # Contraseña de aplicación
DEFAULT_FROM_EMAIL = 'tu-email@gmail.com'
```

## Opción 2: Mailgun (Recomendado para producción)

### Configuración

```python
# Configuración de Email - Mailgun
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.mailgun.org'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'postmaster@tu-dominio.mailgun.org'
EMAIL_HOST_PASSWORD = 'tu-api-key'
DEFAULT_FROM_EMAIL = 'noreply@tu-dominio.com'
```

## Opción 3: SendGrid

### Configuración

```python
# Configuración de Email - SendGrid
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.sendgrid.net'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'apikey'
EMAIL_HOST_PASSWORD = 'tu-api-key-de-sendgrid'
DEFAULT_FROM_EMAIL = 'noreply@tu-dominio.com'
```

## Opción 4: Servidor SMTP Local (Para desarrollo)

Si solo quieres probar sin configurar nada:

```python
# Para desarrollo - Emails en consola
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

Los emails se imprimirán en la consola en lugar de enviarse.

## Verificar Configuración

### 1. Probar desde Django Shell

```python
python manage.py shell
```

```python
from django.core.mail import send_mail

send_mail(
    'Prueba',
    'Este es un email de prueba',
    'tu-email@gmail.com',
    ['destinatario@ejemplo.com'],
    fail_silently=False,
)
```

### 2. Configuración Completa en settings.py

Agrega al final de tu `core/settings.py`:

```python
# ==================== CONFIGURACIÓN DE EMAIL ====================

# Opción A: Gmail (Para desarrollo/pruebas)
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'tu-email@gmail.com'
EMAIL_HOST_PASSWORD = 'contraseña-de-aplicacion'  # Contraseña de app, NO tu contraseña normal
DEFAULT_FROM_EMAIL = 'Taller Motores <tu-email@gmail.com>'
SERVER_EMAIL = 'tu-email@gmail.com'

# Opción B: Para desarrollo - Ver emails en consola
# EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Configuración adicional
EMAIL_TIMEOUT = 30  # Timeout en segundos
```

## Errores Comunes y Soluciones

### Error: "SMTPAuthenticationError"

**Causa**: Contraseña incorrecta o verificación en dos pasos no activada.

**Solución**: 
- Verifica que usas una "Contraseña de aplicación", NO tu contraseña normal de Gmail
- Asegúrate de haber activado la verificación en dos pasos

### Error: "SMTPServerDisconnected"

**Causa**: Configuración incorrecta de host/puerto.

**Solución**: 
- Verifica que `EMAIL_HOST` y `EMAIL_PORT` sean correctos
- Gmail: smtp.gmail.com, puerto 587

### Error: "Connection timed out"

**Causa**: Firewall o problemas de red.

**Solución**: 
- Verifica tu conexión a internet
- Asegúrate de que el puerto 587 no esté bloqueado

## Personalizar Email en views.py

Si quieres cambiar el contenido del email, edita la función `factura_enviar_email` en `views.py`:

```python
# Línea ~XXX en views.py
cuerpo = f"""
Tu mensaje personalizado aquí
Factura: {factura.numero}
Total: RD$ {factura.total:,.2f}

Gracias por su compra.

Nombre de tu Taller
Teléfono: (809) XXX-XXXX
"""
```

## Seguridad

### ⚠️ IMPORTANTE: NO subas tus credenciales a GitHub

1. Crea un archivo `.env` para las credenciales:

```bash
# .env
EMAIL_HOST_USER=tu-email@gmail.com
EMAIL_HOST_PASSWORD=tu-contraseña-de-app
```

2. Instala python-decouple:

```bash
pip install python-decouple
```

3. En settings.py:

```python
from decouple import config

EMAIL_HOST_USER = config('EMAIL_HOST_USER')
EMAIL_HOST_PASSWORD = config('EMAIL_HOST_PASSWORD')
```

4. Agrega `.env` a tu `.gitignore`:

```
.env
*.env
```

## Testing

### Crear un script de prueba

Crea `test_email.py` en la raíz del proyecto:

```python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.core.mail import send_mail

try:
    send_mail(
        'Prueba desde TallerMotor',
        'Este es un email de prueba del sistema.',
        'noreply@tallermotores.com',
        ['tu-email@gmail.com'],  # Cambia por tu email
        fail_silently=False,
    )
    print("✅ Email enviado correctamente!")
except Exception as e:
    print(f"❌ Error al enviar email: {e}")
```

Ejecutar:
```bash
python test_email.py
```

## Producción

Para producción, considera usar:

1. **Mailgun** - Gratis hasta 5,000 emails/mes
2. **SendGrid** - Gratis hasta 100 emails/día
3. **Amazon SES** - Muy económico para alto volumen

## Notas Adicionales

- Los PDFs se generan automáticamente con ReportLab
- Si no tienes ReportLab instalado: `pip install reportlab`
- El PDF incluye todos los detalles de la factura
- Se puede personalizar el diseño del PDF en la función `generar_pdf_factura()`

---

**¿Necesitas ayuda?** Revisa los logs de Django en la consola donde ejecutas `runserver`.