from django import template
from django.utils.html import format_html_join

from ..assets import admin_css

register = template.Library()


@register.simple_tag
def theme_tweaks_admin_css():
    """<link> tags for the admin: palette, button rules, then THEME_TWEAKS_CSS."""
    return format_html_join(
        "\n",
        '<link rel="stylesheet" type="text/css" href="{}">',
        ((url,) for url in admin_css()),
    )
