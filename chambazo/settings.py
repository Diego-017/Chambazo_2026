import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / '.env')

# SECRET_KEY se lee de la variable de entorno DJANGO_SECRET_KEY (ver .env).
# El valor por defecto solo sirve para que el proyecto no truene si alguien
# olvida crear el .env, pero NUNCA debe usarse en producción real.
_CLAVE_INSEGURA = 'django-insecure-chambazo-sprint2-2026'
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', _CLAVE_INSEGURA)

# DEBUG: en tu computadora déjalo en 1 (valor por defecto). En el servidor real pon DJANGO_DEBUG=0.
DEBUG = os.environ.get('DJANGO_DEBUG', '1').strip().lower() in ('1', 'true', 'yes', 'si')

# Dominios permitidos, separados por coma. Ejemplo en producción: DJANGO_ALLOWED_HOSTS=chambazo.sv,www.chambazo.sv
ALLOWED_HOSTS = [h.strip() for h in os.environ.get(
    'DJANGO_ALLOWED_HOSTS', 'localhost,127.0.0.1,[::1],testserver').split(',') if h.strip()]

if not DEBUG:
    if SECRET_KEY == _CLAVE_INSEGURA or SECRET_KEY.startswith('django-insecure'):
        from django.core.exceptions import ImproperlyConfigured
        raise ImproperlyConfigured('Con DJANGO_DEBUG=0 debes definir una DJANGO_SECRET_KEY real y larga en el .env.')
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_SSL_REDIRECT = os.environ.get('DJANGO_SSL_REDIRECT', '1') == '1'
    SECURE_HSTS_SECONDS = 31536000
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = 'Lax'
CSRF_COOKIE_SAMESITE = 'Lax'
X_FRAME_OPTIONS = 'DENY'
SESSION_COOKIE_AGE = 60 * 60 * 24 * 14

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'core',
    'rest_framework',
]
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'core.middleware.MenuLateralMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
ROOT_URLCONF = 'chambazo.urls'
TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates',
    'DIRS': [BASE_DIR / 'core' / 'templates'],
    'APP_DIRS': True,
    'OPTIONS': {'context_processors': [
        'django.template.context_processors.debug',
        'django.template.context_processors.request',
        'django.contrib.auth.context_processors.auth',
        'django.contrib.messages.context_processors.messages',
        'core.context_processors.global_settings',
    ]},
}]
WSGI_APPLICATION = 'chambazo.wsgi.application'
DATABASES = {'default': {
    'ENGINE': 'django.db.backends.sqlite3',
    'NAME': BASE_DIR / 'db.sqlite3',
}}
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator', 'OPTIONS': {'min_length': 8}},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]
LANGUAGE_CODE = 'es-sv'
TIME_ZONE = 'America/El_Salvador'
USE_I18N = True
USE_TZ = True
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static', BASE_DIR / 'core' / 'static']
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
LOGIN_URL = '/login/'
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
MESSAGE_STORAGE = 'django.contrib.messages.storage.session.SessionStorage'

# Sprint 2 — Google Maps
# La clave va en el .env (GOOGLE_MAPS_API_KEY=...). Restríngela por dominio en Google Cloud.
GOOGLE_MAPS_API_KEY = os.environ.get('GOOGLE_MAPS_API_KEY', '')

# Ubicaciones reales de El Salvador
SV_LOCATIONS = [
    {"nombre": "San Salvador Centro", "lat": 13.6929, "lng": -89.2182},
    {"nombre": "Santa Tecla",         "lat": 13.6740, "lng": -89.2797},
    {"nombre": "Soyapango",           "lat": 13.7105, "lng": -89.1520},
    {"nombre": "San Miguel",          "lat": 13.4800, "lng": -88.1800},
    {"nombre": "Santa Ana",           "lat": 13.9933, "lng": -89.5597},
    {"nombre": "Mejicanos",           "lat": 13.7313, "lng": -89.2174},
    {"nombre": "Apopa",               "lat": 13.8060, "lng": -89.1790},
    {"nombre": "Delgado",             "lat": 13.7239, "lng": -89.1680},
    {"nombre": "Usulután",            "lat": 13.3500, "lng": -88.4500},
    {"nombre": "Zacatecoluca",        "lat": 13.5000, "lng": -88.8667},
    {"nombre": "La Libertad",         "lat": 13.4833, "lng": -89.3167},
    {"nombre": "Cojutepeque",         "lat": 13.7167, "lng": -88.9333},
    {"nombre": "Antiguo Cuscatlán",   "lat": 13.6751, "lng": -89.2491},
    {"nombre": "San Marcos",          "lat": 13.6667, "lng": -89.1833},
    {"nombre": "Ilopango",            "lat": 13.7000, "lng": -89.1167},
    {"nombre": "Sonsonante",          "lat": 13.7194, "lng": -89.7244},
    {"nombre": "Ahuachapán",          "lat": 13.9219, "lng": -89.8453},
    {"nombre": "Chalatenango",        "lat": 14.0333, "lng": -88.9333},
    {"nombre": "San Vicente",         "lat": 13.6419, "lng": -88.7836},
    {"nombre": "La Unión",            "lat": 13.3361, "lng": -87.8436},
]

# ── Correo Gmail (chambazosv@gmail.com) ────────────────────────────────────────
# IMPORTANTE: Usa una "App Password" de Google, NO tu contraseña normal.
# Cómo obtenerla:
#   1. Ve a myaccount.google.com → Seguridad
#   2. Activa "Verificación en 2 pasos"
#   3. Busca "Contraseñas de aplicación" → Selecciona "Correo" + "Otro"
#   4. Google genera 16 caracteres → cópialos aquí abajo (sin espacios)
EMAIL_BACKEND      = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST         = 'smtp.gmail.com'
EMAIL_PORT         = 587
EMAIL_USE_TLS      = True
EMAIL_HOST_USER    = os.environ.get('EMAIL_HOST_USER', '')
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_HOST_PASSWORD', '').replace(' ', '')
DEFAULT_FROM_EMAIL = f'Chambazo SV <{EMAIL_HOST_USER}>' if EMAIL_HOST_USER else 'Chambazo SV <chambazosv@gmail.com>'
EMAIL_TIMEOUT = 20  # sin esto, un SMTP bloqueado deja el hilo colgado para siempre

# Si el .env no tiene una contraseña de aplicación real, los correos NO pueden salir por Gmail.
# En vez de fallar en silencio, se imprimen en la terminal del servidor (así ves el código de 6 dígitos).
_PLACEHOLDERS = ('', 'tu_contraseña_de_aplicacion_aqui', 'tu_contrasena_de_aplicacion_aqui')
EMAIL_SIN_CREDENCIALES = (not EMAIL_HOST_USER) or EMAIL_HOST_PASSWORD.lower() in _PLACEHOLDERS
if EMAIL_SIN_CREDENCIALES and os.environ.get('EMAIL_BACKEND', '') == '':
    EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
elif os.environ.get('EMAIL_BACKEND'):
    EMAIL_BACKEND = os.environ['EMAIL_BACKEND']

# Los errores de correo se ven en la terminal con un mensaje claro.
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {'simple': {'format': '%(levelname)s %(name)s: %(message)s'}},
    'handlers': {'console': {'class': 'logging.StreamHandler', 'formatter': 'simple'}},
    'loggers': {'core.email_utils': {'handlers': ['console'], 'level': 'INFO', 'propagate': False}},
}

# API REST: por defecto todo exige sesión; los permisos abiertos se declaran vista por vista.
REST_FRAMEWORK = {
    'DEFAULT_PERMISSION_CLASSES': ['rest_framework.permissions.IsAuthenticatedOrReadOnly'],
    'DEFAULT_THROTTLE_RATES': {'otp': '12/min', 'anon': '120/min'},
}
