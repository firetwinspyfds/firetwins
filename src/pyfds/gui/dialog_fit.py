"""Keeps dialogs inside the screen.

``scrolled(widget)`` puts a tall form into a scroll area so its dialog can be as short as the screen needs.
``install(app)`` is the safety net for every dialog: when one opens taller or wider than the usable screen it is made to fit
and moved into view, so its buttons can always be reached.
"""
from __future__ import annotations

from PySide6.QtCore import QEvent, QObject, QTimer
from PySide6.QtGui import QGuiApplication
from PySide6.QtWidgets import QApplication, QDialog, QFrame, QLayout, QScrollArea, QWidget

_MARGIN = 0.94           # share of the usable screen a dialog may take
_installed = False


def scrolled(widget: QWidget, parent: QWidget | None = None) -> QScrollArea:
    """*widget* inside a frameless scroll area that follows its width."""
    area = QScrollArea(parent)
    area.setWidgetResizable(True)
    area.setFrameShape(QFrame.NoFrame)
    area.setWidget(widget)
    return area


def screen_limit(widget: QWidget | None = None) -> tuple[int, int]:
    """(width, height) a dialog may take on the screen it is on, or on the primary screen."""
    screen = (widget.screen() if widget is not None and widget.isVisible() else None) or QGuiApplication.primaryScreen()
    g = screen.availableGeometry()
    return int(g.width() * _MARGIN), int(g.height() * _MARGIN)


def fit_size(width: int, height: int, widget: QWidget | None = None) -> tuple[int, int]:
    """A wanted size cut down to the screen."""
    mw, mh = screen_limit(widget)
    return min(width, mw), min(height, mh)


def fit_dialog(dlg: QDialog) -> None:
    """Make an open dialog fit the usable screen and move it fully into view."""
    if not dlg.isVisible():
        return
    screen = dlg.screen() or QGuiApplication.primaryScreen()
    avail = screen.availableGeometry()
    mw, mh = screen_limit(dlg)
    frame_extra = max(0, dlg.frameGeometry().height() - dlg.height())          # title bar and borders
    mh = min(mh, avail.height() - frame_extra)
    if dlg.minimumSizeHint().height() > mh and dlg.layout() is not None:
        dlg.layout().setSizeConstraint(QLayout.SetNoConstraint)               # last resort: a form that cannot shrink is cut, not pushed off screen
        dlg.setMinimumHeight(0)
    w, h = min(dlg.width(), mw), min(dlg.height(), mh)
    if (w, h) != (dlg.width(), dlg.height()):
        dlg.resize(w, h)
    fr = dlg.frameGeometry()
    x = min(max(fr.x(), avail.left()), max(avail.left(), avail.right() - fr.width() + 1))
    y = min(max(fr.y(), avail.top()), max(avail.top(), avail.bottom() - fr.height() + 1))
    if (x, y) != (fr.x(), fr.y()):
        dlg.move(x, y)


class _Filter(QObject):
    def eventFilter(self, obj, event):          # noqa: N802 (Qt name)
        if event.type() == QEvent.Show and isinstance(obj, QDialog) and obj.isWindow():
            QTimer.singleShot(0, lambda d=obj: fit_dialog(d))
        return False


def install(app: QApplication | None = None) -> None:
    """Watch every dialog the program opens (once)."""
    global _installed
    app = app or QApplication.instance()
    if app is None or _installed:
        return
    _installed = True
    app._pyfds_dialog_fit = _Filter(app)
    app.installEventFilter(app._pyfds_dialog_fit)
