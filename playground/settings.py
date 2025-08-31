"""
Django settings for playground project.
Generado con Django 5.2.5
"""

from pathlib import Path
import os

# 📂 Base del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent

# ⚠️ Clave secreta (no usar en producción)
SECRET_KEY = "django-insecure-clave-falsa-de-prueba"

# 🔧 Debug solo en desarrollo
DEBUG = True

ALLOWED_HOSTS = []

# 📦 Apps instaladas
INSTALLED_APPS = [
    # Django por defecto
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Tus apps
    "blog",
    "userapp",
    "messaging",
    "userprofile",  # si ya la tienes creada
]

# ⚙️ Middlewares
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# 🌐 Configuración de URLs
ROOT_URLCONF = "playground.urls"

# 🎨 Templates
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],   # carpeta templates/ en la raíz
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# 🗃️ Base de datos (SQLite por defecto)
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

# 🌍 Idioma y zona horaria
LANGUAGE_CODE = "es-es"
TIME_ZONE = "America/Santiago"
USE_I18N = True
USE_TZ = True

# 🖼️ Archivos estáticos y media
STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]      # donde pondrás CSS/JS/imagenes
STATIC_ROOT = BASE_DIR / "staticfiles"        # para producción (collectstatic)

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"               # donde se guardan imágenes subidas

# 🔑 Login/logout
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "home"
LOGOUT_REDIRECT_URL = "home"

# Evita warnings en Django 5+
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
