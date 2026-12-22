"""Dialogs stay inside the usable screen (dialog_fit): a too-tall form scrolls and an oversized dialog is cut down and moved into view."""
import os
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QDialog, QLabel, QVBoxLayout, QScrollArea
from pyfds.gui import dialog_fit


@pytest.fixture(scope="module")
def app():
    return QApplication.instance() or QApplication([])


def test_fit_size_cuts_to_the_screen(app):
    g = app.primaryScreen().availableGeometry()
    w, h = dialog_fit.fit_size(10 ** 5, 10 ** 5)
    assert w <= g.width() and h <= g.height() * 1.0
    assert dialog_fit.fit_size(100, 100) == (100, 100)


def test_scrolled_wraps_a_tall_form_in_a_scroll_area(app):
    tall = QLabel("x")
    tall.setMinimumHeight(5000)
    area = dialog_fit.scrolled(tall)
    assert isinstance(area, QScrollArea) and area.widget() is tall
    assert area.minimumSizeHint().height() < 1000          # the dialog around it no longer needs 5000 px


def test_open_dialog_is_made_to_fit_and_moved_into_view(app):
    dialog_fit.install(app)
    g = app.primaryScreen().availableGeometry()
    d = QDialog()
    lay = QVBoxLayout(d)
    lay.addWidget(QLabel("form"))
    d.resize(g.width() * 2, g.height() * 2)
    d.move(g.right() - 10, g.bottom() - 10)
    d.show()
    dialog_fit.fit_dialog(d)
    fr = d.frameGeometry()
    assert fr.height() <= g.height() and fr.width() <= g.width()
    assert fr.left() >= g.left() and fr.top() >= g.top() and fr.bottom() <= g.bottom() + 1 and fr.right() <= g.right() + 1
    d.close()


def test_a_form_that_cannot_shrink_is_cut_not_pushed_off_screen(app):
    g = app.primaryScreen().availableGeometry()
    d = QDialog()
    lay = QVBoxLayout(d)
    big = QLabel("x")
    big.setMinimumHeight(g.height() * 2)
    lay.addWidget(big)
    d.show()
    dialog_fit.fit_dialog(d)
    assert d.frameGeometry().height() <= g.height()
    d.close()
