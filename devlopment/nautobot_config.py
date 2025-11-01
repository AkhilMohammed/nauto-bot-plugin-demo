import os

PLUGINS = [
    "nautobot_demo_plugin"
]

SECRET_KEY = os.getenv("NAUTOBOT_SECRET_KEY", "demo_secret")

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.getenv("NAUTOBOT_DB_NAME", "nautobot"),
        "USER": os.getenv("NAUTOBOT_DB_USER", "nautobot"),
        "PASSWORD": os.getenv("NAUTOBOT_DB_PASSWORD", "nautobot"),
        "HOST": os.getenv("NAUTOBOT_DB_HOST", "postgres"),
        "PORT": os.getenv("NAUTOBOT_DB_PORT", "5432"),
    }
}
