# djangocms-theme-tweaks

Cleaner buttons and a softer dark mode for django CMS 5, on top of
[djangocms-simple-admin-style](https://github.com/django-cms/djangocms-simple-admin-style).

- **Admin:** solid primary Save button, soft-filled secondary buttons, a red
  Delete button kept on the far side, even spacing, visible keyboard focus.
- **Toolbar (front end):** the same button styles for the toolbar, sideframe
  and modal buttons. Loaded only when the toolbar is shown.
- **Dark mode:** charcoal backgrounds instead of pure black.

All colors are CSS variables, so each site can brand it with a few lines.

## Install

```bash
pip install "djangocms-theme-tweaks @ git+https://github.com/shelbybark/djangocms-theme-tweaks.git@v0.1.0"
```

```python
INSTALLED_APPS = [
    "djangocms_theme_tweaks",            # must come before simple-admin-style
    "djangocms_simple_admin_style",
    "django.contrib.admin",
    ...
]
```

No template changes are needed. The admin picks up the theme through its own
`admin/base_site.html`, and the toolbar through a registered `CMSToolbar`.

## Branding a site

Create a stylesheet in the site and list it in the settings. It loads after the
theme's CSS, in both the admin and the toolbar:

```python
THEME_TWEAKS_CSS = ["css/cms-brand.css"]
THEME_TWEAKS_VERSION = STATIC_QUERYSTRING  # optional cache buster
```

```css
/* css/cms-brand.css */
:root {
    --tt-action-bg: light-dark(#1b7a9c, #2aace2);   /* primary buttons */
    --tt-action-bg-hover: light-dark(#145d77, #6dc4e8);
    --tt-action-fg: light-dark(#fff, #050814);
    --tt-theme-dark: #1b7a9c;    /* CMS accent: links, highlights */
    --tt-theme-light: #b9e3f4;
}
```

`light-dark(light, dark)` gives each value for light and dark mode.

| Token | Used for | Default |
| --- | --- | --- |
| `--tt-action-bg`, `-hover`, `-fg` | Save, Edit, Publish | slate blue; hover is derived |
| `--tt-btn-bg`, `-hover`, `-fg` | Cancel, Preview, Create | light gray / charcoal |
| `--tt-danger-bg`, `-hover`, `-fg` | Delete | red |
| `--tt-focus-ring` | keyboard focus outline | `--tt-action-bg` |
| `--tt-radius` | button corners | `8px` |
| `--tt-theme-dark`, `--tt-theme-light` | django CMS accent (`--dca-dark`, `--dca-light`) | blue |

To change the dark-mode grays, override the `--dca-*` variables from
`palette.css` in your stylesheet, using the selector `html:root:root:root`.

## Compatibility

Built against django CMS 5.1 and djangocms-simple-admin-style 5.2. The rules
depend on their CSS variable and class names (`--dca-*`, `.cms-btn`,
`.submit-row`), so check the admin and toolbar after upgrading either one.

## License

MIT. See [LICENSE](LICENSE).
