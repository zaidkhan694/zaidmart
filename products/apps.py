from django.apps import AppConfig


class ProductsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"

    # 2. Must match the exact folder name of your application
    name = "products"

    # 3. This method runs automatically exactly once when Django boots up
    def ready(self):
        # Explicitly import the signals package to register the receivers.
        # Do not import handlers at the top of this file to avoid circular imports.
        import products.signals
