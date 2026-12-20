"""La clase de las apps instaladas (.desktop), sin avisos de obsoleto.

Desde GLib 2.86, Gio.DesktopAppInfo está obsoleto y vive en GioUnix (cada
uso escribía un PyGIDeprecationWarning en los registros). En sistemas con
GLib más viejo, GioUnix no existe y se usa la de siempre."""
from __future__ import annotations

import gi
from gi.repository import Gio

try:
    gi.require_version("GioUnix", "2.0")
    from gi.repository import GioUnix
    DesktopAppInfo = GioUnix.DesktopAppInfo
except (ValueError, ImportError):
    DesktopAppInfo = Gio.DesktopAppInfo
