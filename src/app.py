#!/usr/bin/python3
# -*- coding: utf-8 -*-
"""MAINUAN OTIMIZADOR - interface gráfica (Qt)."""
import os
import sys
import math
import html
from string import Template

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n  # noqa: E402
from i18n import _  # noqa: E402

i18n.set_lang(i18n.detect_lang())  # idioma do sistema, detetado automaticamente

import common as C  # noqa: E402
import core  # noqa: E402
import syspages  # noqa: E402

try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from PySide6.QtCore import Qt, Signal
except ImportError:  # alternativa: PyQt5
    from PyQt5 import QtCore, QtGui, QtWidgets
    from PyQt5.QtCore import Qt, pyqtSignal as Signal

# ---- Paletas derivadas do logo Mainuan (gradiente turquesa) ----
THEMES = {
    "dark": dict(BG="#0A1A1E", PANEL="#0F2329", CARD="#133038", BORDER="#1E4650", TEXT="#E8F8F9",
                 MUTED="#8DB8BD", ACCENT="#0CCFD9", ACCENT2="#06ADB7", DEEP="#018993",
                 WARN="#F5B83D", DANGER="#F0604D", OK="#2ED8A0", ONACC="#04262A"),
    "light": dict(BG="#EAF5F6", PANEL="#F7FCFC", CARD="#FFFFFF", BORDER="#C3DEE1", TEXT="#0B2A2E",
                  MUTED="#527C82", ACCENT="#0899A3", ACCENT2="#06ADB7", DEEP="#018993",
                  WARN="#B87400", DANGER="#CF3A2A", OK="#0E8F66", ONACC="#FFFFFF"),
}
T = dict(THEMES["dark"])
FONT = "sans-serif"


def set_theme(dark):
    T.clear()
    T.update(THEMES["dark" if dark else "light"])


def build_qss():
    return Template("""
QWidget { background: $BG; color: $TEXT; font-family: "$FONT"; font-size: 10pt; }
QLabel { background: transparent; }
QLabel#h1 { font-size: 18pt; font-weight: bold; }
QLabel#h2 { font-size: 12pt; font-weight: bold; }
QLabel#muted { color: $MUTED; }
QFrame#sidebar { background: $PANEL; border-right: 1px solid $BORDER; }
QLabel#navsec { color: $MUTED; font-size: 8pt; font-weight: bold; padding: 10px 16px 2px 16px; }
QFrame#navline { background: $BORDER; max-height: 1px; min-height: 1px; margin: 6px 14px; }
QFrame#card { background: $CARD; border: 1px solid $BORDER; border-radius: 14px; }
QFrame#card QLabel { background: transparent; }
QFrame#pagehead { background: qlineargradient(x1:0,y1:0,x2:1,y2:1, stop:0 $PANEL, stop:1 $BG);
  border-bottom: 1px solid $BORDER; }
QFrame#pagehead QLabel { background: transparent; }
QLabel#hicon { background: $CARD; border: 1px solid $BORDER; border-radius: 12px; }
QFrame#applybar { background: $CARD; border: 1px solid $ACCENT2; border-radius: 12px; }
QFrame#applybar QLabel { background: transparent; }
QFrame#sep { background: $BORDER; border: none; margin: 8px 0; }
QFrame#segbox { background: $PANEL; border: 1px solid $BORDER; border-radius: 9px; }
QFrame#segbox QPushButton { background: transparent; border: none; border-radius: 7px; padding: 5px 12px; color: $MUTED; }
QFrame#segbox QPushButton:hover { color: $TEXT; }
QFrame#segbox QPushButton:checked { background: $DEEP; color: white; font-weight: bold; }
QPushButton { background: $CARD; border: 1px solid $BORDER; border-radius: 8px; padding: 7px 14px; }
QPushButton:hover { border-color: $ACCENT2; }
QPushButton:disabled { color: $MUTED; }
QPushButton#iconbtn { padding: 7px; }
QPushButton#primary { background: qlineargradient(x1:0,y1:0,x2:0,y2:1, stop:0 $ACCENT2, stop:1 $DEEP);
  color: $ONACC; font-weight: bold; border: none; }
QPushButton#primary:hover { background: $ACCENT2; }
QPushButton#primary:disabled { background: $BORDER; color: $MUTED; }
QPushButton#danger { border-color: $DANGER; color: $DANGER; }
QPushButton#danger:disabled { border-color: $BORDER; color: $MUTED; }
QPushButton#nav { text-align: left; padding: 9px 14px; border: none; border-radius: 0; background: transparent; }
QPushButton#nav:hover { background: $CARD; }
QPushButton#nav:checked { background: $CARD; color: $ACCENT; border-left: 3px solid $ACCENT; font-weight: bold; }
QTableWidget { background: $PANEL; alternate-background-color: $BG; border: 1px solid $BORDER;
  border-radius: 10px; selection-background-color: $DEEP; selection-color: white; gridline-color: $BORDER; }
QTableWidget::item { padding: 2px 6px; border-bottom: 1px solid $BORDER; }
QHeaderView::section { background: $CARD; color: $MUTED; border: none; border-bottom: 1px solid $BORDER;
  padding: 7px 6px; font-weight: bold; font-size: 9pt; }
QComboBox, QSpinBox, QLineEdit { background: $PANEL; border: 1px solid $BORDER; border-radius: 8px; padding: 5px 9px; min-height: 24px; }
QLineEdit:focus { border-color: $ACCENT2; }
QComboBox QAbstractItemView { background: $PANEL; color: $TEXT; selection-background-color: $DEEP;
  border: 1px solid $BORDER; }
QTextBrowser { background: $PANEL; border: 1px solid $BORDER; border-radius: 10px; padding: 6px; }
QScrollArea { border: none; }
QRadioButton, QCheckBox { spacing: 8px; background: transparent; }
QCheckBox::indicator { width: 16px; height: 16px; border: 2px solid $MUTED; border-radius: 5px; background: $PANEL; }
QCheckBox::indicator:hover { border-color: $ACCENT; }
QCheckBox::indicator:checked { border-color: $ACCENT; background: $ACCENT;
  image: url($CHECK); }
QScrollBar:vertical { background: transparent; width: 12px; margin: 0; }
QScrollBar::handle:vertical { background: $BORDER; border-radius: 6px; min-height: 30px; }
QScrollBar::handle:vertical:hover { background: $ACCENT2; }
QScrollBar:horizontal { background: transparent; height: 12px; margin: 0; }
QScrollBar::handle:horizontal { background: $BORDER; border-radius: 6px; min-width: 30px; }
QScrollBar::handle:horizontal:hover { background: $ACCENT2; }
QScrollBar::add-line, QScrollBar::sub-line { height: 0; width: 0; }
QPushButton#nav[collapsed="true"] { padding: 9px 0px; text-align: center; }
QMessageBox, QDialog { background: $BG; }
QWidget#plain, QFrame#plain { background: transparent; }
QLabel#cardtitle { color: $MUTED; font-size: 9pt; font-weight: bold; }
QLabel#big { font-size: 19pt; font-weight: bold; }
QPushButton#small { padding: 4px 12px; font-size: 9pt; }
QPushButton#link { border: none; background: transparent; color: $ACCENT; padding: 0 2px; font-size: 9pt; }
QPushButton#link:hover { text-decoration: underline; }
QPushButton::menu-indicator { width: 0; }
QProgressBar { background: $BORDER; border: none; border-radius: 3px; max-height: 6px; min-height: 6px; }
QProgressBar::chunk { background: $ACCENT; border-radius: 3px; }
QStatusBar { background: $PANEL; color: $MUTED; border-top: 1px solid $BORDER; }
QSplitter::handle { background: transparent; width: 10px; }
QMenu { background: $PANEL; color: $TEXT; border: 1px solid $BORDER; padding: 4px; }
QMenu::item { padding: 6px 18px; border-radius: 4px; }
QMenu::item:selected { background: $DEEP; color: white; }
QToolTip { background: $PANEL; color: $TEXT; border: 1px solid $BORDER; padding: 4px; }
""").substitute(FONT=FONT, CHECK=check_png(), **T)


_CHECK_CACHE = {}


def check_png():
    """Ficheiro PNG temporário com o visto da caixa de seleção (na cor do texto sobre o destaque)."""
    key = T["ONACC"]
    if key not in _CHECK_CACHE:
        import tempfile
        pm = QtGui.QPixmap(32, 32)
        pm.fill(Qt.GlobalColor.transparent)
        p = QtGui.QPainter(pm)
        p.setRenderHint(QtGui.QPainter.RenderHint.Antialiasing)
        pen = QtGui.QPen(QtGui.QColor(T["ONACC"]), 4.5)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
        p.setPen(pen)
        p.drawPolyline(QtGui.QPolygonF([QtCore.QPointF(7, 17), QtCore.QPointF(13, 23), QtCore.QPointF(25, 9)]))
        p.end()
        fd, path = tempfile.mkstemp(prefix="mainuan-check-", suffix=".png")
        os.close(fd)
        pm.save(path, "PNG")
        import atexit
        atexit.register(lambda p=path: os.path.exists(p) and os.remove(p))
        _CHECK_CACHE[key] = path
    return _CHECK_CACHE[key]


def pick_font():
    try:
        fams = set(QtGui.QFontDatabase.families())
    except TypeError:
        fams = set(QtGui.QFontDatabase().families())
    for f in ("Inter", "Noto Sans", "Ubuntu", "Open Sans", "Segoe UI", "DejaVu Sans"):
        if f in fams:
            return f
    return "sans-serif"


def qt_is_dark():
    try:
        cs = QtGui.QGuiApplication.styleHints().colorScheme()
        if cs == Qt.ColorScheme.Dark:
            return True
        if cs == Qt.ColorScheme.Light:
            return False
    except (AttributeError, TypeError):
        pass
    return QtWidgets.QApplication.palette().color(QtGui.QPalette.ColorRole.Window).lightness() < 128


def detect_dark():
    d = core.system_is_dark()
    return qt_is_dark() if d is None else d


LOGO_PATHS = ["/usr/share/icons/hicolor/256x256/apps/mainuan-otimizador.png",
              os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.png")]


def logo_pixmap(size):
    for p in LOGO_PATHS:
        if os.path.exists(p):
            pm = QtGui.QPixmap(p)
            return pm.scaled(size, size, Qt.AspectRatioMode.KeepAspectRatio,
                             Qt.TransformationMode.SmoothTransformation)
    return QtGui.QPixmap()


def draw_pixmap(kind, color, size=22):
    """Ícone desenhado em código (canvas 44x44, escalado)."""
    px = size * 2
    pm = QtGui.QPixmap(px, px)
    pm.fill(Qt.GlobalColor.transparent)
    p = QtGui.QPainter(pm)
    p.setRenderHint(QtGui.QPainter.RenderHint.Antialiasing)
    p.scale(px / 44.0, px / 44.0)
    pen = QtGui.QPen(QtGui.QColor(color), 3.2)
    pen.setCapStyle(Qt.PenCapStyle.RoundCap)
    pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
    p.setPen(pen)
    p.setBrush(Qt.BrushStyle.NoBrush)
    P, R = QtCore.QPointF, QtCore.QRectF
    s, c = 44.0, 22.0
    if kind == "ram":
        p.drawRoundedRect(R(4, 9, s - 8, s - 22), 3, 3)
        for x in (9, 18, 27):
            p.drawRect(R(x, 15, 8, 8))
        for x in range(10, 36, 7):
            p.drawLine(P(x, s - 13), P(x, s - 7))
    elif kind in ("cpu", "chip"):
        p.drawRoundedRect(R(11, 11, s - 22, s - 22), 4, 4)
        p.drawRect(R(17, 17, s - 34, s - 34))
        for v in (17, 22, 27):
            p.drawLine(P(v, 4), P(v, 11)); p.drawLine(P(v, s - 11), P(v, s - 4))
            p.drawLine(P(4, v), P(11, v)); p.drawLine(P(s - 11, v), P(s - 4, v))
    elif kind == "menu":
        for y in (12, 22, 32):
            p.drawLine(P(8, y), P(s - 8, y))
    elif kind == "check":
        p.drawEllipse(R(5, 5, s - 10, s - 10))
        p.drawPolyline(QtGui.QPolygonF([P(13, 23), P(20, 30), P(32, 15)]))
    elif kind == "bolt":
        p.drawPolyline(QtGui.QPolygonF([P(c + 4, 4), P(12, c + 3), P(c, c + 3), P(c - 4, s - 4),
                                        P(s - 12, c - 3), P(c, c - 3), P(c + 4, 4)]))
    elif kind == "overview":
        p.drawRoundedRect(R(6, 6, 14, 18), 3, 3)
        p.drawRoundedRect(R(24, 6, 14, 10), 3, 3)
        p.drawRoundedRect(R(24, 20, 14, 18), 3, 3)
        p.drawRoundedRect(R(6, 28, 14, 10), 3, 3)
    elif kind == "services":
        p.drawEllipse(R(c - 11, c - 11, 22, 22))
        p.drawEllipse(R(c - 4.5, c - 4.5, 9, 9))
        for k in range(8):
            a = math.radians(k * 45)
            p.drawLine(P(c + 11 * math.cos(a), c + 11 * math.sin(a)), P(c + 17 * math.cos(a), c + 17 * math.sin(a)))
    elif kind == "clock":
        p.drawEllipse(R(5, 5, s - 10, s - 10))
        p.drawPolyline(QtGui.QPolygonF([P(c, 12), P(c, c), P(29, 27)]))
    elif kind == "logs":
        path = QtGui.QPainterPath()
        path.moveTo(12, 5)
        path.lineTo(32, 5)
        path.quadTo(37, 5, 37, 10)
        path.lineTo(37, 34)
        path.quadTo(37, 39, 32, 39)
        path.lineTo(12, 39)
        path.quadTo(7, 39, 7, 34)
        path.lineTo(7, 10)
        path.quadTo(7, 5, 12, 5)
        p.drawPath(path)
        for y in (14, 22, 30):
            p.drawLine(P(14, y), P(30 if y != 30 else 24, y))
    elif kind == "diagnosis":
        p.drawRoundedRect(R(4, 8, s - 8, s - 18), 5, 5)
        p.drawPolyline(QtGui.QPolygonF([P(9, 22), P(16, 22), P(19.5, 14), P(24.5, 30), P(28, 20), P(30.5, 22), P(35, 22)]))
        p.drawLine(P(16, s - 6), P(s - 16, s - 6))
    elif kind == "optimize":
        body = QtGui.QPainterPath()
        body.moveTo(c, 4)
        body.quadTo(33, 11, 31, 28)
        body.lineTo(13, 28)
        body.quadTo(11, 11, c, 4)
        body.closeSubpath()
        p.drawPath(body)
        p.drawEllipse(R(c - 4, 14, 8, 8))
        p.drawPolyline(QtGui.QPolygonF([P(14, 22), P(7, 32), P(14, 31)]))
        p.drawPolyline(QtGui.QPolygonF([P(30, 22), P(37, 32), P(30, 31)]))
        p.drawLine(P(c, 33), P(c, 40))
    elif kind == "boot":
        p.drawEllipse(R(7, 10, s - 14, s - 14))
        p.drawLine(P(c, 10), P(c, 5))
        p.drawLine(P(17, 5), P(27, 5))
        p.drawLine(P(c, 27), P(30, 19))
        p.drawPoint(P(c, 27))
    elif kind == "history":
        p.drawArc(R(6, 6, s - 12, s - 12), 120 * 16, 300 * 16)
        p.drawPolyline(QtGui.QPolygonF([P(7, 9), P(13.5, 8), P(14.5, 15)]))
        p.drawPolyline(QtGui.QPolygonF([P(c, 13), P(c, c), P(29, 26)]))
    elif kind == "refresh":
        p.drawArc(R(8, 8, s - 16, s - 16), 40 * 16, 280 * 16)
        p.drawPolyline(QtGui.QPolygonF([P(36, 22), P(32.5, 31), P(25, 27)]))
    elif kind == "play":
        p.drawPolygon(QtGui.QPolygonF([P(14, 9), P(34, c), P(14, 35)]))
    elif kind == "warn":
        p.drawPolygon(QtGui.QPolygonF([P(c, 6), P(39, 36), P(5, 36)]))
        p.drawLine(P(c, 17), P(c, 25))
        p.drawPoint(P(c, 31))
    elif kind == "shield":
        sh = QtGui.QPainterPath()
        sh.moveTo(c, 5)
        sh.lineTo(36, 10)
        sh.quadTo(36, 31, c, 39)
        sh.quadTo(8, 31, 8, 10)
        sh.closeSubpath()
        p.drawPath(sh)
    elif kind == "disk":
        p.drawRoundedRect(R(5, 12, s - 10, s - 24), 4, 4)
        p.drawLine(P(5, 24), P(s - 5, 24))
        p.drawPoint(P(31, 28))
    else:  # info
        p.drawEllipse(R(6, 6, s - 12, s - 12))
        p.drawPoint(P(c, 15)); p.drawLine(P(c, 21), P(c, 31))
    p.end()
    pm.setDevicePixelRatio(2.0)
    return pm


def make_icon(kind):
    """Ícone de navegação: cor normal e cor de destaque quando selecionado."""
    ic = QtGui.QIcon()
    ic.addPixmap(draw_pixmap(kind, T["TEXT"]), QtGui.QIcon.Mode.Normal, QtGui.QIcon.State.Off)
    ic.addPixmap(draw_pixmap(kind, T["ACCENT"]), QtGui.QIcon.Mode.Normal, QtGui.QIcon.State.On)
    return ic


def label(text, name=None, wrap=False):
    l = QtWidgets.QLabel(text)
    if name:
        l.setObjectName(name)
    l.setWordWrap(wrap)
    return l


def card():
    f = QtWidgets.QFrame()
    f.setObjectName("card")
    return f


def make_table(headers, multi=True):
    t = QtWidgets.QTableWidget(0, len(headers))
    t.setHorizontalHeaderLabels(headers)
    t.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectionBehavior.SelectRows)
    t.setSelectionMode(QtWidgets.QAbstractItemView.SelectionMode.ExtendedSelection if multi
                       else QtWidgets.QAbstractItemView.SelectionMode.SingleSelection)
    t.setEditTriggers(QtWidgets.QAbstractItemView.EditTrigger.NoEditTriggers)
    t.verticalHeader().setVisible(False)
    t.setAlternatingRowColors(True)
    t.setShowGrid(False)
    t.setFocusPolicy(Qt.FocusPolicy.NoFocus)
    t.horizontalHeader().setStretchLastSection(True)
    t.horizontalHeader().setDefaultAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
    return t


def titem(text, num=None):
    it = QtWidgets.QTableWidgetItem()
    if num is not None:
        it.setData(Qt.ItemDataRole.DisplayRole, num)
    else:
        it.setText(str(text))
    return it


def ask(parent, title, text):
    mb = QtWidgets.QMessageBox(parent)
    mb.setWindowTitle(title)
    mb.setText(text)
    yes = mb.addButton(_("Sim"), QtWidgets.QMessageBox.ButtonRole.YesRole)
    mb.addButton(_("Não"), QtWidgets.QMessageBox.ButtonRole.NoRole)
    mb.exec()
    return mb.clickedButton() == yes


def warn(parent, title, text):
    mb = QtWidgets.QMessageBox(parent)
    mb.setWindowTitle(title)
    mb.setText(text)
    mb.addButton(_("OK"), QtWidgets.QMessageBox.ButtonRole.AcceptRole)
    mb.exec()


def fit_dialog(dlg, w, h):
    """Dimensiona o diálogo para caber na área útil do ecrã (fora de painéis)."""
    a = QtWidgets.QApplication.primaryScreen().availableGeometry()
    dlg.resize(max(360, min(w, a.width() - 60)), max(300, min(h, a.height() - 110)))


def scroll_wrap(page, min_h=0, min_w=700):
    """Coloca uma página dentro de uma área com barra de deslocamento."""
    page.setMinimumSize(min_w, min_h)
    sa = QtWidgets.QScrollArea()
    sa.setWidgetResizable(True)
    sa.setFrameShape(QtWidgets.QFrame.Shape.NoFrame)
    sa.setWidget(page)
    return sa


def notify(parent, title, message, ok=True):
    """Janela de resultado com botão Fechar."""
    dlg = QtWidgets.QDialog(parent)
    dlg.setWindowTitle(title)
    fit_dialog(dlg, 540, 340)
    lay = QtWidgets.QVBoxLayout(dlg)
    lay.setContentsMargins(30, 26, 30, 22)
    lay.setSpacing(12)
    ic = QtWidgets.QLabel()
    ic.setPixmap(draw_pixmap("check" if ok else "info", T["OK"] if ok else T["WARN"], 56))
    ic.setAlignment(Qt.AlignmentFlag.AlignCenter)
    lay.addWidget(ic)
    h = label(title.upper(), "h2")
    h.setAlignment(Qt.AlignmentFlag.AlignCenter)
    lay.addWidget(h)
    m = label(message, None, True)
    m.setAlignment(Qt.AlignmentFlag.AlignCenter)
    lay.addWidget(m)
    lay.addStretch(1)
    b = QtWidgets.QPushButton(_("Fechar"))
    b.setObjectName("primary")
    b.setMinimumWidth(170)
    b.clicked.connect(dlg.accept)
    lay.addWidget(b, 0, Qt.AlignmentFlag.AlignHCenter)
    dlg.exec()


# ------------------------------------------------------------ HTML organizado
def esc(s):
    return html.escape(str(s))


def section(title):
    return (f'<div style="margin-top:14px;margin-bottom:5px;color:{T["ACCENT"]};'
            f'font-size:9pt;font-weight:600">{esc(title.upper())}</div>')


def page_html(body):
    return (f'<html><body style="font-family:\'{FONT}\';font-size:10pt;color:{T["TEXT"]};'
            f'background:{T["PANEL"]}">{body}</body></html>')


# ==================================================================== Tarefas
class Task(QtCore.QThread):
    done = Signal(object, object)

    def __init__(self, fn, args, cb, parent=None):
        super().__init__(parent)
        self.fn, self.args, self.cb = fn, args, cb

    def run(self):
        try:
            res = self.fn(*self.args)
        except Exception as ex:  # noqa: BLE001
            res = ex
        self.done.emit(self, res)


# ==================================================================== Acerca
class AboutPage(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        lay = QtWidgets.QVBoxLayout(self)
        lay.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lay.setSpacing(6)
        logo = QtWidgets.QLabel()
        logo.setPixmap(logo_pixmap(128))
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lay.addWidget(logo)
        t = label(C.APP_NAME, "h1")
        t.setAlignment(Qt.AlignmentFlag.AlignCenter)
        lay.addWidget(t)
        for txt in (_("Versão {v}").format(v=C.VERSION), _("Autor: {a}").format(a=C.AUTHOR), "",
                    _("Gestão dos serviços e temporizadores do systemd, registos do sistema,"),
                    _("diagnóstico e reparação, otimização e análise de arranque,"),
                    _("com histórico de alterações que podem ser desfeitas."), "",
                    _("Licença: GPL-3.0 ou posterior")):
            l = label(txt, "muted")
            l.setAlignment(Qt.AlignmentFlag.AlignCenter)
            lay.addWidget(l)
        lay.addSpacing(14)
        keys = QtWidgets.QGridLayout()
        keys.setHorizontalSpacing(18)
        keys.setVerticalSpacing(4)
        for i, (k, d) in enumerate((("F1", _("Acerca")), ("F5", _("Atualizar a página")),
                                    ("Ctrl+I", _("Mais informações da página")),
                                    ("Ctrl+Tab", _("Página seguinte / anterior (com Shift)")),
                                    ("Ctrl+Q", _("Sair")))):
            kl = label(k)
            kl.setStyleSheet(f"QLabel {{ background: {T['CARD']}; border: 1px solid {T['BORDER']}; border-radius: 6px; "
                             f"padding: 2px 8px; font-family: monospace; }}")
            kl.setAlignment(Qt.AlignmentFlag.AlignCenter)
            keys.addWidget(kl, i, 0)
            keys.addWidget(label(d, "muted"), i, 1)
        kw = QtWidgets.QWidget()
        kw.setObjectName("plain")
        kw.setLayout(keys)
        lay.addWidget(kw, 0, Qt.AlignmentFlag.AlignHCenter)


# ============================================================ Janela principal
class MainWindow(QtWidgets.QMainWindow):
    def __init__(self, dark):
        super().__init__()
        self.setWindowTitle(C.APP_NAME)
        self.dark = dark
        self.tasks = set()
        self.tick_n = 0

        central = QtWidgets.QWidget()
        self.setCentralWidget(central)
        h = QtWidgets.QHBoxLayout(central)
        h.setContentsMargins(0, 0, 0, 0)
        h.setSpacing(0)

        self.collapsed = True
        self.side = QtWidgets.QFrame()
        self.side.setObjectName("sidebar")
        sl = QtWidgets.QVBoxLayout(self.side)
        sl.setContentsMargins(0, 10, 0, 12)
        sl.setSpacing(1)
        self.b_toggle = QtWidgets.QPushButton()
        self.b_toggle.setObjectName("nav")
        self.b_toggle.setIconSize(QtCore.QSize(22, 22))
        self.b_toggle.clicked.connect(lambda _c=False: self.set_sidebar(not self.collapsed))
        sl.addWidget(self.b_toggle)
        head = QtWidgets.QHBoxLayout()
        head.setContentsMargins(12, 8, 8, 8)
        self.logo = QtWidgets.QLabel()
        self.logo.setPixmap(logo_pixmap(40))
        self.logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        head.addWidget(self.logo)
        self.brand = label("", None)
        head.addWidget(self.brand)
        head.addStretch(1)
        sl.addLayout(head)

        self.stack = QtWidgets.QStackedWidget()
        syspages.bind(sys.modules[__name__])
        self.p_over = syspages.OverviewPage(self)
        self.p_svc = syspages.ServicesPage(self)
        self.p_tim = syspages.TimersPage(self)
        self.p_logs = syspages.LogsPage(self)
        self.p_diag = syspages.DiagnosisPage(self)
        self.p_opt = syspages.OptimizationPage(self)
        self.p_boot = syspages.BootPage(self)
        self.p_hist = syspages.HistoryPage(self)
        self.p_about = AboutPage()
        self.sys_pages = [self.p_over, self.p_svc, self.p_tim, self.p_logs, self.p_diag, self.p_opt,
                          self.p_boot, self.p_hist]
        # (chave, texto, ícone, página, altura mínima, secção)
        pages = [("overview", _("Resumo"), "overview", self.p_over, 560, None),
                 ("services", _("Serviços"), "services", self.p_svc, 520, _("Gerir")),
                 ("timers", _("Temporizadores"), "clock", self.p_tim, 480, None),
                 ("logs", _("Registos"), "logs", self.p_logs, 520, None),
                 ("diagnosis", _("Diagnóstico"), "diagnosis", self.p_diag, 400, None),
                 ("optimization", _("Otimização"), "optimize", self.p_opt, 480, _("Desempenho")),
                 ("boot", _("Análise de arranque"), "boot", self.p_boot, 480, None),
                 ("history", _("Histórico"), "history", self.p_hist, 420, _("Atividade"))]
        self.idx = {}
        self.pages_by_index = []
        self.nav = []
        self.sec_labels = []
        self.sec_lines = []

        def add_nav(key, txt, ic, page, min_h, layout):
            i = len(self.nav)
            self.idx[key] = i
            self.pages_by_index.append(page)
            b = QtWidgets.QPushButton("  " + txt)
            b.setObjectName("nav")
            b.setProperty("kind", ic)
            b.setProperty("label", txt)
            b.setIconSize(QtCore.QSize(20, 20))
            b.setCheckable(True)
            b.setAutoExclusive(True)
            b.clicked.connect(lambda _c=False, n=i: self.goto(n))
            layout.addWidget(b)
            self.nav.append(b)
            if isinstance(page, syspages.SysPage):
                host = QtWidgets.QWidget()
                hv = QtWidgets.QVBoxLayout(host)
                hv.setContentsMargins(0, 0, 0, 0)
                hv.setSpacing(0)
                hv.addWidget(page.header)
                hv.addWidget(scroll_wrap(page, min_h, 640), 1)
                self.stack.addWidget(host)
            else:
                self.stack.addWidget(scroll_wrap(page, min_h, 520))

        for key, txt, ic, page, min_h, sec in pages:
            if sec:
                s = label(sec.upper(), "navsec")
                line = QtWidgets.QFrame()
                line.setObjectName("navline")
                sl.addWidget(s)
                sl.addWidget(line)
                self.sec_labels.append(s)
                self.sec_lines.append(line)
            add_nav(key, txt, ic, page, min_h, sl)
        sl.addStretch(1)
        line = QtWidgets.QFrame()
        line.setObjectName("navline")
        sl.addWidget(line)
        add_nav("about", _("Acerca"), "info", self.p_about, 0, sl)
        self.ver = label(f"v{C.VERSION}", "muted")
        sl.addWidget(self.ver, 0, Qt.AlignmentFlag.AlignHCenter)
        h.addWidget(self.side)
        h.addWidget(self.stack, 1)
        self.set_sidebar(True)
        self.restyle()
        self.setup_shortcuts()

        self.timer = QtCore.QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.timer.start(1000)
        self.cur = -1
        self.goto(0)

        self.initial_size()

    # ---- atalhos de teclado
    def setup_shortcuts(self):
        try:
            Sc = QtGui.QShortcut
        except AttributeError:
            Sc = QtWidgets.QShortcut
        for seq, fn in (("F1", lambda: self.goto_name("about")),
                        ("F5", self.reload_current),
                        ("Ctrl+I", self.notes_current),
                        ("Ctrl+Tab", lambda: self.step_page(1)),
                        ("Ctrl+Shift+Tab", lambda: self.step_page(-1)),
                        ("Ctrl+Backtab", lambda: self.step_page(-1)),
                        ("Ctrl+Q", self.close)):
            sc = Sc(QtGui.QKeySequence(seq), self)
            sc.setContext(Qt.ShortcutContext.ApplicationShortcut)
            sc.activated.connect(fn)

    def current_page(self):
        return self.pages_by_index[self.stack.currentIndex()]

    def reload_current(self):
        pg = self.current_page()
        if isinstance(pg, syspages.SysPage):
            pg.reload(True)

    def notes_current(self):
        pg = self.current_page()
        if isinstance(pg, syspages.SysPage):
            pg.show_notes()

    def step_page(self, d):
        self.goto((self.stack.currentIndex() + d) % len(self.nav))

    # ---- barra lateral recolhível
    def set_sidebar(self, collapsed):
        self.collapsed = collapsed
        self.side.setFixedWidth(64 if collapsed else 230)
        self.brand.setVisible(not collapsed)
        self.ver.setVisible(not collapsed)
        self.logo.setPixmap(logo_pixmap(34 if collapsed else 40))
        for s in self.sec_labels:
            s.setVisible(not collapsed)
        for b in self.nav + [self.b_toggle]:
            b.setProperty("collapsed", collapsed)
            b.style().unpolish(b)
            b.style().polish(b)
        for b in self.nav:
            b.setText("" if collapsed else "  " + b.property("label"))
            b.setToolTip(b.property("label"))
        self.b_toggle.setIcon(make_icon("menu"))
        self.b_toggle.setText("" if collapsed else "  " + _("Recolher menu"))
        self.b_toggle.setToolTip(_("Expandir menu") if collapsed else _("Recolher menu"))

    # ---- tamanho e posição dentro da área útil do ecrã
    def _avail(self):
        scr = self.screen() or QtWidgets.QApplication.primaryScreen()
        return scr.availableGeometry()

    @staticmethod
    def _margins():
        wayland = os.environ.get("XDG_SESSION_TYPE", "").lower() == "wayland"
        return 60, (140 if wayland else 100)  # inclui barra de título e painel

    def initial_size(self):
        a = self._avail()
        mw, mh = self._margins()
        self.setMinimumSize(min(780, a.width() - mw), min(500, a.height() - mh))
        self.resize(min(1240, a.width() - mw), min(800, a.height() - mh))
        self.move(a.left() + (a.width() - self.width()) // 2, a.top() + (a.height() - self.height()) // 2)

    def fit_to_screen(self):
        """Depois de visível (com moldura conhecida): garante que a janela não fica sob o painel nem fora do ecrã."""
        a = self._avail()
        fg = self.frameGeometry()
        extra_w, extra_h = fg.width() - self.width(), fg.height() - self.height()
        w = min(self.width(), a.width() - 20 - extra_w)
        h = min(self.height(), a.height() - 20 - extra_h)
        if (w, h) != (self.width(), self.height()):
            self.resize(w, h)
            fg = self.frameGeometry()
        x = max(a.left() + 10, min(fg.x(), a.right() - fg.width() - 9))
        y = max(a.top() + 10, min(fg.y(), a.bottom() - fg.height() - 9))
        if (x, y) != (fg.x(), fg.y()):
            self.move(x, y)

    def restyle(self):
        """Reaplica cores (tema claro/escuro) a tudo o que não depende só da folha de estilos."""
        QtWidgets.QApplication.instance().setStyleSheet(build_qss())
        self.brand.setText("<b>MAINUAN</b><br><span style='color:%s'>OTIMIZADOR</span>" % T["ACCENT"])
        for b in self.nav:
            b.setIcon(make_icon(b.property("kind")))
        self.b_toggle.setIcon(make_icon("menu"))
        for pg in self.sys_pages:
            pg.on_theme()

    def check_theme(self):
        dark = detect_dark()
        if dark != self.dark:
            self.dark = dark
            set_theme(dark)
            self.restyle()

    def goto(self, n):
        if 0 <= self.cur < len(self.pages_by_index) and self.cur != n:
            old = self.pages_by_index[self.cur]
            if hasattr(old, "deactivate"):
                old.deactivate()
        self.cur = n
        self.nav[n].setChecked(True)
        self.stack.setCurrentIndex(n)
        pg = self.pages_by_index[n]
        if hasattr(pg, "activate"):
            pg.activate()

    def goto_name(self, key):
        self.goto(self.idx[key])

    def open_service(self, name, scope="system"):
        """Abre a página Serviços com o serviço indicado selecionado."""
        self.p_svc.pending = (scope, name)
        self.p_svc.search.setText("")
        self.goto_name("services")
        self.p_svc.reload(True)

    def open_logs(self, unit="", scope="system", prio=None):
        """Abre a página Registos filtrada pela unidade indicada."""
        self.p_logs.set_filter(unit, scope, prio)
        self.goto_name("logs")

    def invalidate(self, key):
        """Marca uma página como desatualizada: volta a ler os dados quando for aberta."""
        self.pages_by_index[self.idx[key]].loaded_at = 0

    def run_task(self, fn, args, cb):
        t = Task(fn, args, cb, self)
        self.tasks.add(t)
        t.done.connect(self._task_done)
        t.finished.connect(self._task_finished)
        t.start()

    def _task_done(self, task, res):
        task.cb(res)

    def _task_finished(self):
        self.tasks.discard(self.sender())

    def tick(self):
        self.tick_n += 1
        if self.tick_n % 3 == 0:
            self.check_theme()

    def closeEvent(self, e):
        for t in list(self.tasks):
            t.wait(3000)
        super().closeEvent(e)


def main():
    global FONT
    if any(a in ("-h", "--help") for a in sys.argv[1:]):
        print(f"{C.APP_NAME} {C.VERSION}\n"
              + _("Uso: mainuan-otimizador [-h] [--version]") + "\n\n"
              + _("Atalhos: F1 Acerca · F5 Atualizar · Ctrl+I Mais informações · Ctrl+Tab Página seguinte · Ctrl+Q Sair"))
        return 0
    if "--version" in sys.argv[1:]:
        print(C.VERSION)
        return 0
    QtWidgets.QApplication.setApplicationName("mainuan-otimizador")
    app = QtWidgets.QApplication(sys.argv)
    app.setApplicationDisplayName(C.APP_NAME)
    app.setDesktopFileName("mainuan-otimizador")
    FONT = pick_font()
    dark = detect_dark()
    set_theme(dark)
    app.setStyleSheet(build_qss())
    app.setWindowIcon(QtGui.QIcon(logo_pixmap(256)))
    w = MainWindow(dark)
    w.show()
    QtCore.QTimer.singleShot(80, w.fit_to_screen)
    QtCore.QTimer.singleShot(400, w.fit_to_screen)
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
