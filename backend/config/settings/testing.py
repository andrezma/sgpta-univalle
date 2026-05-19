from .base import *  # noqa: F401, F403

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "sgpta_test",
        "USER": "sgpta_user",
        "PASSWORD": "sgpta_pass",
        "HOST": "db",
        "PORT": "5432",
        "TEST": {"NAME": "sgpta_test"},
    }
}

EMAIL_BACKEND = "django.core.mail.backends.locmem.EmailBackend"

PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]

AXES_ENABLED = False
