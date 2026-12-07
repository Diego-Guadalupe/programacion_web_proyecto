import reflex as rx

config = rx.Config(
    app_name="derechos_mujeres_app",
    tailwind={
        "theme": {
            "extend": {
                "colors": {
                    "brand-purple": "#6b21a8",
                    "brand-pink": "#be185d",
                }
            }
        }
    }
)