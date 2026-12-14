"""Round-trip regressions found by the Validation-input scan: MATL constant next to a ramp, explicit PRES default, HVAC DUCT_ID order."""
from __future__ import annotations

from pyfds.io.fds_parser import FdsParser
from pyfds.io.fds_writer import FdsWriter


def _roundtrip(tmp_path, body: str) -> str:
    src = tmp_path / "in.fds"
    src.write_text("&HEAD CHID='t' /\n" + body + "\n&TAIL /\n")
    return FdsWriter().to_string(FdsParser().parse(str(src)))


def _line(text: str, key: str) -> str:
    return next(x for x in text.splitlines() if x.startswith(key))


def test_matl_keeps_specific_heat_next_to_ramp(tmp_path):
    out = _roundtrip(tmp_path, "&MATL ID='CHAR', DENSITY=70, SPECIFIC_HEAT=1.5, CONDUCTIVITY_RAMP='k', SPECIFIC_HEAT_RAMP='cp' /\n"
                               "&RAMP ID='k', T=20, F=0.1 /\n&RAMP ID='k', T=800, F=0.2 /\n"
                               "&RAMP ID='cp', T=20, F=1.0 /\n&RAMP ID='cp', T=800, F=2.0 /")
    line = _line(out, "&MATL")
    assert "SPECIFIC_HEAT=1.5" in line and "SPECIFIC_HEAT_RAMP='cp'" in line and "CONDUCTIVITY_RAMP='k'" in line


def test_matl_ramp_only_writes_no_constant(tmp_path):
    out = _roundtrip(tmp_path, "&MATL ID='W', DENSITY=360, SPECIFIC_HEAT_RAMP='cp' /\n&RAMP ID='cp', T=20, F=1.0 /\n&RAMP ID='cp', T=800, F=2.0 /")
    assert "SPECIFIC_HEAT=" not in _line(out, "&MATL").replace("SPECIFIC_HEAT_RAMP", "")


def test_explicit_max_pressure_iterations_ten_is_kept(tmp_path):
    out = _roundtrip(tmp_path, "&PRES VELOCITY_TOLERANCE=0.0001, MAX_PRESSURE_ITERATIONS=10 /")
    assert "MAX_PRESSURE_ITERATIONS=10" in _line(out, "&PRES")


def test_node_duct_id_order_is_kept(tmp_path):
    out = _roundtrip(tmp_path, "&HVAC TYPE_ID='NODE', ID='N0', XYZ=0,0,4 /\n&HVAC TYPE_ID='NODE', ID='N1', DUCT_ID='B1_2','B0_1', XYZ=0,0,3 /\n"
                               "&HVAC TYPE_ID='NODE', ID='N2', XYZ=0,0,2 /\n"
                               "&HVAC TYPE_ID='DUCT', ID='B0_1', NODE_ID='N0','N1', AREA=1, LOSS=0,0 /\n"
                               "&HVAC TYPE_ID='DUCT', ID='B1_2', NODE_ID='N1','N2', AREA=1, LOSS=0,0 /")
    n1 = next(x for x in out.splitlines() if "ID='N1'" in x and "NODE'" in x)
    assert "DUCT_ID='B1_2','B0_1'" in n1.replace(" ", "") or "DUCT_ID='B1_2', 'B0_1'" in n1
