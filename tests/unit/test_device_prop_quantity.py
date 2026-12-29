"""A device that uses a PROP with its own quantity (sprinkler, link, detector) must not override it with TEMPERATURE."""
import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from pyfds.api.controller import FdsApi
from pyfds.domain.model import Device, Prop
from pyfds.gui.editors.model import EntityEditorModel


def _api():
    api = FdsApi(); api.new(chid="t", title="t")
    api.add_entity(Prop(name="LINK", quantity="SPRINKLER LINK TEMPERATURE", rti=148.0, activation_temperature=74.0))
    api.add_entity(Prop(name="TC", diameter=0.003))
    return api


def test_new_device_takes_the_prop_quantity():
    api = _api()
    assert api.add_entity(Device(name="a", prop_id="LINK")).quantity == ""
    d = Device(name="b", prop_id="LINK")
    api.devices.add(d)
    assert d.quantity == ""
    assert api.devices.add_sprinkler([1.0, 1.0, 2.0], "LINK", id="c").quantity == ""
    api.add_entity(Prop(name="NOZ", flow_rate=5.0))                       # a nozzle switched on by the clock
    api.add_entity(Prop(name="BARE_LINK", activation_temperature=74.0))
    assert api.devices.add_sprinkler([1.0, 1.0, 2.0], "NOZ", id="d").quantity == "TIME"
    assert api.devices.add_sprinkler([1.0, 1.0, 2.0], "MISSING", id="f").quantity == "TIME"
    assert api.devices.add_sprinkler([1.0, 1.0, 2.0], "BARE_LINK", id="g").quantity == "SPRINKLER LINK TEMPERATURE"
    assert api.add_entity(Device(name="e", prop_id="TC")).quantity == "TEMPERATURE"


def test_a_chosen_quantity_is_kept():
    api = _api()
    assert api.add_entity(Device(name="a", prop_id="LINK", quantity="TEMPERATURE")).quantity == "TEMPERATURE"


def test_editing_the_prop_and_undo():
    api = _api()
    d = api.devices.create_default("s")
    model = EntityEditorModel(api, "devices")
    assert "QUANTITY" not in model.record(d, {"prop_id": "LINK"})
    model.apply(d, {"prop_id": "LINK"})
    assert d.quantity == ""
    api.history.undo()
    assert (d.prop_id, d.quantity) == (None, "TEMPERATURE")
    model.apply(d, {"prop_id": "LINK"})
    api.devices.update(d, prop_id="TC")
    assert d.quantity == "TEMPERATURE"


def test_multi_edit():
    api = _api()
    ds = [api.devices.create_default(n) for n in ("x", "y")]
    api.devices.update_many(ds, prop_id="LINK")
    assert [d.quantity for d in ds] == ["", ""]
    api.history.undo()
    assert [(d.prop_id, d.quantity) for d in ds] == [(None, "TEMPERATURE")] * 2


def test_dialog_keeps_the_empty_quantity():
    from PySide6.QtWidgets import QApplication
    _app = QApplication.instance() or QApplication([])
    from pyfds.gui.editors.collection_editor import EntityCollectionEditor
    api = _api()
    api.add_entity(Device(name="s", prop_id="LINK"))
    dialog = EntityCollectionEditor(api, "devices", "Edit Devices")
    dialog.select("s")
    dialog._on_ok()
    assert api.devices.get("s").quantity == ""
