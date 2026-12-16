#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""MAINUAN OTIMIZADOR - funções partilhadas (interface e helper com privilégios)."""
import subprocess

APP_NAME = "MAINUAN OTIMIZADOR"
APP_ID = "mainuan-otimizador"
VERSION = "3.0.0"
AUTHOR = "David Caixinha"


def read(path, default=""):
    try:
        with open(path, "r", errors="replace") as f:
            return f.read().strip()
    except OSError:
        return default


def run(cmd, timeout=15):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout or "").strip()
    except (OSError, subprocess.TimeoutExpired):
        return 1, ""


def meminfo():
    d = {}
    for line in read("/proc/meminfo").splitlines():
        k, _sep, v = line.partition(":")
        try:
            d[k] = int(v.split()[0])
        except (ValueError, IndexError):
            pass
    return d
