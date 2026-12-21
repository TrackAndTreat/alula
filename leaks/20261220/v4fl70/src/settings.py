import os

SECRET_KEY = "django-insecure-UP/0IZW2TtbYiiCzSWKrqJi7IMH7XI0Bg8jlgsvK"
DEBUG = True
ALLOWED_HOSTS = ["demohubti.website", "www.demohubti.website"]

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "demohubti_prod",
        "USER": "postgres",
        "PASSWORD": "aF&68$E4k%r37&Xm",
        "HOST": "db-prod.demohubti.website",
        "PORT": "5432",
    }
}