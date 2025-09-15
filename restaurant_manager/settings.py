"""
Django settings for restaurant_manager project.
"""

from pathlib import Path
from django.contrib.messages import constants as messages

# --- БАЗОВЫЕ НАСТРОЙКИ ---
BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "django-insecure-v+jwhf14^!wvj%i(s#o3tszimu6&-n5c24-y@&*xg$@#%mg((3"
DEBUG = True
ALLOWED_HOSTS = []


# --- УСТАНОВЛЕННЫЕ ПРИЛОЖЕНИЯ ---
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # твое приложение
    "bookings",
]


# --- ПРОМЕЖУТОЧНОЕ ПО ---
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]


# --- URL и WSGI ---
ROOT_URLCONF = "restaurant_manager.urls"
WSGI_APPLICATION = "restaurant_manager.wsgi.application"


# --- ШАБЛОНЫ ---
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],  # общая папка для шаблонов
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]


# --- БАЗА ДАННЫХ ---
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


# --- ВАЛИДАЦИЯ ПАРОЛЕЙ ---
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]


# --- ЛОКАЛИЗАЦИЯ ---
LANGUAGE_CODE = "ru-ru"
TIME_ZONE = "Asia/Almaty"
USE_I18N = True
USE_TZ = True


# --- СТАТИКА ---
STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"


# --- МЕДИА ---
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"


# --- СООБЩЕНИЯ ---
MESSAGE_TAGS = {
    messages.DEBUG: "debug",
    messages.INFO: "info",
    messages.SUCCESS: "success",
    messages.WARNING: "warning",
    messages.ERROR: "danger",
}


# --- АВТОРИЗАЦИЯ ---
LOGIN_URL = '/accounts/login/'
LOGIN_REDIRECT_URL = '/bookings/'   # куда попадёшь после входа
LOGOUT_REDIRECT_URL = '/'           # после выхода на главную

# --- PRIMARY KEY ---
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"