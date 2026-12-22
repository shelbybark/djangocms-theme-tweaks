"""Stylesheet URLs for the admin and the toolbar.

Settings:
    THEME_TWEAKS_CSS: static paths of the site's own stylesheets, loaded after the
        package's (e.g. ["css/cms-brand.css"] to set the --tt-* tokens).
    THEME_TWEAKS_VERSION: optional string added to the cache-busting query, so a
        site can bump it on deploy (e.g. its STATIC_QUERYSTRING).
"""
from django.conf import settings
from django.templatetags.static import static

from . import __version__

PALETTE = "djangocms_theme_tweaks/css/palette.css"
ADMIN = "djangocms_theme_tweaks/css/admin.css"
TOOLBAR = "djangocms_theme_tweaks/css/toolbar.css"


def _url(path):
    version = __version__
    extra = getattr(settings, "THEME_TWEAKS_VERSION", "")
    if extra:
        version = f"{version}.{extra}"
    return f"{static(path)}?v={version}"


def _site_css():
    paths = getattr(settings, "THEME_TWEAKS_CSS", ())
    if isinstance(paths, str):
        paths = [paths]
    return list(paths)


def admin_css():
    return [_url(p) for p in (PALETTE, ADMIN, *_site_css())]


def toolbar_css():
    return [_url(p) for p in (PALETTE, TOOLBAR, *_site_css())]
