#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""MAINUAN OTIMIZADOR - helper executado como root via pkexec.
Todos os argumentos são validados; nada é executado através de shell."""
import os
import sys
import re
import json
import subprocess

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n  # noqa: E402
from i18n import _  # noqa: E402


def out(msg):
    print(msg, flush=True)


# ------------------------------------------------------------ serviços e pacotes
SVC_UNIT_RE = r"[A-Za-z0-9@._:\\-]+\.(service|socket|timer|path|target|mount|swap)"
SVC_ACTIONS = {
    "start": [["start"]], "stop": [["stop"]], "restart": [["restart"]],
    "enable": [["unmask"], ["enable"]], "disable": [["disable"]],
    "enable-now": [["unmask"], ["enable", "--now"]], "disable-now": [["disable", "--now"]],
}


def _res(unit, action, ok, message=""):
    print("@@RES " + json.dumps(dict(unit=unit, action=action, ok=ok, message=message), ensure_ascii=False), flush=True)


def _run_msg(cmd, env=None, timeout=1700):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, env=env)
    except (OSError, subprocess.TimeoutExpired) as e:
        return False, str(e)
    msg = ((p.stderr or "") + (p.stdout or "")).strip().splitlines()
    return p.returncode == 0, ("" if p.returncode == 0 else (msg[-1] if msg else _("falhou")))


def cmd_svc_batch(arg):
    """Executa vários passos de serviços/pacotes numa só autenticação. Tudo validado; sem shell."""
    import sysmgr
    steps = json.loads(arg)
    if not isinstance(steps, list) or len(steps) > 400:
        raise ValueError(_("comando inválido"))
    apt_env = dict(os.environ, DEBIAN_FRONTEND="noninteractive", LC_ALL="C")
    for st in steps:
        unit, act = str(st.get("unit", "")), str(st.get("action", ""))
        try:
            if act in SVC_ACTIONS:
                if not re.fullmatch(SVC_UNIT_RE, unit):
                    raise ValueError(_("nome de serviço inválido"))
                if act in ("stop", "restart", "disable", "disable-now") and sysmgr.is_protected(unit):
                    raise ValueError(_("'{n}' é um serviço essencial").format(n=unit))
                ok, msg = True, ""
                for c in SVC_ACTIONS[act]:
                    if c == ["unmask"]:
                        _run_msg(["systemctl", "unmask", unit])
                        continue
                    ok, msg = _run_msg(["systemctl"] + c + [unit])
                    if not ok:
                        break
                _res(unit, act, ok, msg)
            elif act in ("package-reinstall", "package-install"):
                if not re.fullmatch(r"[a-z0-9][a-z0-9+.\-]*(:[a-z0-9]+)?", unit):
                    raise ValueError(_("nome de pacote inválido"))
                cmd = ["apt-get", "install", "-y"] + (["--reinstall"] if act == "package-reinstall" else []) + [unit]
                ok, msg = _run_msg(cmd, apt_env)
                _res(unit, act, ok, msg)
            elif act == "dpkg-configure":
                ok, msg = _run_msg(["dpkg", "--configure", "-a"], apt_env)
                _res(unit, act, ok, msg)
            elif act == "apt-fix-broken":
                ok, msg = _run_msg(["apt-get", "-f", "install", "-y"], apt_env)
                _res(unit, act, ok, msg)
            elif act == "remove-link":
                real = os.path.abspath(unit)
                if (not real.startswith("/etc/systemd/system/") or not os.path.islink(real) or os.path.exists(real)
                        or not (os.path.realpath(os.path.dirname(real)) + "/").startswith("/etc/systemd/system/")):
                    raise ValueError(_("ligação inválida"))
                os.remove(real)
                _res(unit, act, True)
            elif act == "add-journal-group":
                uid = int(os.environ.get("PKEXEC_UID", "-1"))
                import pwd
                user = pwd.getpwuid(uid).pw_name if uid > 0 else ""
                if not user:
                    raise ValueError(_("utilizador desconhecido"))
                grp = "systemd-journal" if os.path.exists("/usr/bin/journalctl") else "adm"
                ok, msg = _run_msg(["usermod", "-aG", grp, user])
                _res(unit, act, ok, msg)
            else:
                raise ValueError(_("ação inválida"))
        except (ValueError, OSError, KeyError) as e:
            _res(unit, act, False, str(e))
    if any(s.get("action") in SVC_ACTIONS for s in steps):
        _run_msg(["systemctl", "daemon-reload"])


def main(argv):
    args = argv[1:]
    if args and args[0].startswith("--lang="):
        i18n.set_lang(args[0][7:])
        args = args[1:]
    if os.geteuid() != 0:
        out(_("Este helper tem de ser executado como root."))
        return 1
    if not args:
        out("uso: helper.py [--lang=xx] <comando> [args]")
        return 2
    c, a = args[0], args[1:]
    try:
        if c == "svc-batch" and len(a) == 1:
            cmd_svc_batch(a[0])
        else:
            out(_("comando inválido"))
            return 2
    except (ValueError, OSError, json.JSONDecodeError) as e:
        out(_("Erro:") + f" {e}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
