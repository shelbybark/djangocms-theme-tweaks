"""Adds the theme's CSS to the django CMS toolbar.

The toolbar renders the media of every registered toolbar class into its own
sekizai "css" block (after cms.base.css), only when the toolbar is shown. So
public pages never load these files, and site templates need no changes.
"""
from cms.toolbar_base import CMSToolbar
from cms.toolbar_pool import toolbar_pool
from django.forms import Media

from .assets import toolbar_css


@toolbar_pool.register
class ThemeTweaksToolbar(CMSToolbar):
    @property
    def media(self):
        return Media(css={"all": toolbar_css()})
