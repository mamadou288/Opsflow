from django.core.management.color import color_style
from django.utils.termcolors import make_style

def write_output(message, level="info"):
    """
    Stylise la sortie console pour les commandes management.
    Usage: write_output("Roles initialisés", "info")
    """
    styles = {
        "info": color_style().SUCCESS,
        "warning": color_style().WARNING,
        "error": color_style().ERROR,
        "title": make_style(opts=("bold",)),
    }
    style_func = styles.get(level, lambda x: x)
    print(style_func(message))
