# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (C) 2026 Huy Pham
"""UI translations without gettext tooling (the project has no build step).

English source strings stay in the code, wrapped in _(). Each other language is one
module `jonsbo_th_locale_<code>.py` with a `TRANSLATIONS = {english: translated}` dict,
plus one entry in LANGUAGES below. Strings with variables are written as
_("… {name} …").format(name=…), so the catalog key is the template, not the result.
Log lines and command-line help are not translated.
"""

import importlib
import os

# Language names are shown in their own language; only "System default" is translated.
LANGUAGES = {"auto": "System default", "en": "English", "vi": "Tiếng Việt"}

_catalog = {}
_current = "en"


def system_language():
    """Language code from the environment (first of LC_ALL, LC_MESSAGES, LANG, LANGUAGE that is set)."""
    for var in ("LC_ALL", "LC_MESSAGES", "LANG", "LANGUAGE"):
        value = os.environ.get(var)
        if value:
            first = value.split(":")[0]                      # LANGUAGE may be a list: vi:en
            code = first.split(".")[0].split("@")[0].split("_")[0].lower()
            return code if code in LANGUAGES and code != "auto" else "en"
    return "en"


def resolve(code):
    """Concrete language code for a config value ('auto' -> system language, unknown -> English)."""
    if code == "auto":
        return system_language()
    return code if code in LANGUAGES else "en"


def set_language(code):
    """Switch the UI language. Returns the concrete language code in use."""
    global _catalog, _current
    lang = resolve(code)
    catalog = {}
    if lang != "en":
        try:
            catalog = importlib.import_module(f"jonsbo_th_locale_{lang}").TRANSLATIONS
        except (ImportError, AttributeError):
            lang = "en"
    _catalog, _current = catalog, lang
    return lang


def current_language():
    return _current


def _(s):
    """Translation of the English string s in the current language (s itself if there is none)."""
    return _catalog.get(s) or s


def language_name(code):
    """Display name for a LANGUAGES key."""
    return _(LANGUAGES[code]) if code == "auto" else LANGUAGES[code]
