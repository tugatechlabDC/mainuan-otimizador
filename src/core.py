#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""MAINUAN OTIMIZADOR - funções sem privilégios usadas pela interface."""
import os
import re
import shutil
import subprocess
import configparser

import i18n
from i18n import _
import common as C

HELPER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "helper.py")


# ------------------------------------------------------------- helper root
def run_helper(*args, timeout=900):
    cmd = [HELPER, "--lang=" + i18n.get_lang()] + [str(a) for a in args]
    if os.geteuid() != 0:
        cmd = ["pkexec"] + cmd
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return 124, _("Tempo esgotado.")
    except OSError as e:
        return 127, _("Não foi possível executar o helper: {e}").format(e=e)
    out = ((p.stdout or "") + (p.stderr or "")).strip()
    if p.returncode in (126, 127) and not out:
        return p.returncode, _("Autenticação cancelada ou recusada.")
    return p.returncode, out


# ------------------------------------------------------------- tema
def _portal_scheme():
    """Preferência de cor do portal XDG (freedesktop): 1 = escuro, 2 = claro, 0 = sem preferência."""
    if shutil.which("gdbus"):
        cmd = ["gdbus", "call", "--session", "--dest", "org.freedesktop.portal.Desktop",
               "--object-path", "/org/freedesktop/portal/desktop",
               "--method", "org.freedesktop.portal.Settings.Read",
               "org.freedesktop.appearance", "color-scheme"]
    elif shutil.which("dbus-send"):
        cmd = ["dbus-send", "--session", "--print-reply=literal", "--dest=org.freedesktop.portal.Desktop",
               "/org/freedesktop/portal/desktop", "org.freedesktop.portal.Settings.Read",
               "string:org.freedesktop.appearance", "string:color-scheme"]
    else:
        return None
    rc, out = C.run(cmd, timeout=2)
    if rc != 0:
        return None
    m = re.search(r"uint32\s+(\d)", out)
    return int(m.group(1)) if m else None


def _kde_dark():
    kde = os.path.expanduser("~/.config/kdeglobals")
    if not os.path.exists(kde):
        return None
    cp = configparser.ConfigParser(interpolation=None, strict=False, delimiters=("=",))
    cp.optionxform = str
    try:
        cp.read(kde, encoding="utf-8")
        r, g, b = [int(x) for x in cp["Colors:Window"]["BackgroundNormal"].split(",")[:3]]
        return (0.299 * r + 0.587 * g + 0.114 * b) < 128
    except (KeyError, ValueError, configparser.Error, OSError):
        return None


def _gtk_dark():
    """Nome do tema GTK nos ficheiros de configuração (palavra «dark» no nome)."""
    for path in (os.path.expanduser("~/.config/gtk-4.0/settings.ini"),
                 os.path.expanduser("~/.config/gtk-3.0/settings.ini")):
        cp = configparser.ConfigParser(interpolation=None, strict=False)
        try:
            cp.read(path, encoding="utf-8")
            s = cp["Settings"]
        except (KeyError, configparser.Error, OSError):
            continue
        if s.get("gtk-application-prefer-dark-theme", "").strip().lower() in ("1", "true"):
            return True
        name = s.get("gtk-theme-name", "")
        if name:
            return "dark" in name.lower()
    return None


def system_is_dark():
    """True/False consoante o tema do sistema; None se não for possível saber."""
    sch = _portal_scheme()
    if sch == 1:
        return True
    if sch == 2:
        return False
    for probe in (_kde_dark, _gtk_dark):
        v = probe()
        if v is not None:
            return v
    return None
