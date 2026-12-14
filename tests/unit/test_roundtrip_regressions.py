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


def test_surf_tau_v_default_and_two_step_reac_are_typed_and_written(tmp_path):
    from pyfds.io.fds_parser import FdsParser
    src = tmp_path / "in.fds"
    src.write_text("&HEAD CHID='t' /\n&SURF ID='INS', ADIABATIC=.TRUE., DEFAULT=.TRUE., TAU_V=0. /\n"
                   "&REAC FUEL='ACETONE', N_SIMPLE_CHEMISTRY_REACTIONS=2, AIT_EXCLUSION_ZONE=-0.1,0.1,-0.1,0.1,-0.2,0.1, AUTO_IGNITION_TEMPERATURE=465. /\n&TAIL /\n")
    p = FdsParser().parse(str(src))
    s = next(x for x in p.surfaces if x.name == "INS"); r = p.reactions[0]
    assert s.default is True and s.tau_v == 0.0
    assert r.n_simple_chemistry_reactions == 2 and r.ait_exclusion_zone == [-0.1, 0.1, -0.1, 0.1, -0.2, 0.1]
    out = FdsWriter().to_string(p)
    assert "DEFAULT=.TRUE." in _line(out, "&SURF") and "TAU_V=0" in _line(out, "&SURF")
    assert "N_SIMPLE_CHEMISTRY_REACTIONS=2" in _line(out, "&REAC") and "AIT_EXCLUSION_ZONE=-0.1,0.1,-0.1,0.1,-0.2,0.1" in _line(out, "&REAC").replace(" ", "")


def test_radi_path_length_is_typed_and_written(tmp_path):
    src = tmp_path / "in.fds"
    src.write_text("&HEAD CHID='t' /\n&RADI NUMBER_RADIATION_ANGLES=600, PATH_LENGTH=50. /\n&TAIL /\n")
    p = FdsParser().parse(str(src))
    assert p.radi.path_length == 50.0 and p.radi.number_radiation_angles == 600
    assert "PATH_LENGTH=50" in _line(FdsWriter().to_string(p), "&RADI")


def test_every_quantity_documented_in_the_fds_user_guide_can_be_authored():
    """Found by the Bouchair case: 'MASS FLUX Y' (mass flow through a plane) and 143 other documented quantities were rejected."""
    from pyfds.domain.quantities import CONTEXT_DEVC, CONTEXT_SLCF, validate_quantity
    for q in ("MASS FLUX X", "MASS FLUX Y", "MASS FLUX Z", "ADVECTIVE MASS FLUX Z", "ENTHALPY FLUX Z", "ACTUATED SPRINKLERS", "FRICTION VELOCITY"):
        assert validate_quantity(q, CONTEXT_DEVC), q
    assert validate_quantity("ABSOLUTE PRESSURE", CONTEXT_SLCF)
    assert validate_quantity("TEMPERATURE", CONTEXT_DEVC) and not validate_quantity("NOT A QUANTITY", CONTEXT_DEVC)


def test_prop_keeps_fds_defaults_when_values_are_unset_and_spray_pattern_is_typed(tmp_path):
    """FDS defaults are RTI 100, C_FACTOR 0, OFFSET 0.05; FireTwins used to write 50, 0.7 and 0.1 for a PROP that did not set them."""
    src = tmp_path / "in.fds"
    src.write_text("&HEAD CHID='t' /\n&PART ID='w', SPEC_ID='WATER VAPOR' /\n&PROP ID='N', PART_ID='w', FLOW_RATE=10., PARTICLE_VELOCITY=10., SPRAY_ANGLE=0.,45., "
                   "SPRAY_PATTERN_SHAPE='UNIFORM', PARTICLES_PER_SECOND=20000 /\n&TAIL /\n")
    p = FdsParser().parse(str(src))
    n = p.props[0]
    assert n.rti is None and n.c_factor is None and n.offset is None
    assert n.spray_pattern_shape == "UNIFORM" and n.particles_per_second == 20000
    line = _line(FdsWriter().to_string(p), "&PROP")
    assert " RTI=" not in line and " C_FACTOR=" not in line and " OFFSET=" not in line
    assert "SPRAY_PATTERN_SHAPE='UNIFORM'" in line and "PARTICLES_PER_SECOND=20000" in line


def test_surf_area_multiplier_is_typed_and_written(tmp_path):
    src = tmp_path / "in.fds"
    src.write_text("&HEAD CHID='t' /\n&MATL ID='W', DENSITY=400. /\n&SURF ID='CRIB', MATL_ID='W', THICKNESS=0.025, AREA_MULTIPLIER=7.5 /\n&TAIL /\n")
    p = FdsParser().parse(str(src))
    assert next(s for s in p.surfaces if s.name == "CRIB").area_multiplier == 7.5
    assert "AREA_MULTIPLIER=7.5" in _line(FdsWriter().to_string(p), "&SURF")


def test_matl_mw_is_typed_and_written(tmp_path):
    src = tmp_path / "in.fds"
    src.write_text("&HEAD CHID='t' /\n&MATL ID='BENZENE', DENSITY=879., MW=78.1 /\n&TAIL /\n")
    p = FdsParser().parse(str(src))
    assert next(m for m in p.materials if m.name == "BENZENE").mw == 78.1
    assert "MW=78.1" in _line(FdsWriter().to_string(p), "&MATL")


def test_device_vent_and_bndf_keywords_are_typed_not_extras(tmp_path):
    src = tmp_path / "in.fds"
    src.write_text("&HEAD CHID='t' /\n&MESH IJK=10,10,10, XB=0,1,0,1,0,1 /\n"
                   "&DEVC ID='a', QUANTITY='TEMPERATURE', XB=0,1,0,1,0,1, SPATIAL_STATISTIC='MEAN', STATISTICS_START=5., POINTS=10, OUTPUT=.FALSE., DEPTH=0.01 /\n"
                   "&VENT XB=0,1,0,1,0,0, SURF_ID='OPEN', COLOR='RED', MULT_ID='M' /\n&VENT XYZ=.5,.5,0, RADIUS=0.2, SURF_ID='OPEN' /\n"
                   "&BNDF QUANTITY='WALL TEMPERATURE', CELL_CENTERED=.TRUE. /\n&TAIL /\n")
    p = FdsParser().parse(str(src))
    for o in list(p.devices) + list(p.vents) + list(p.bndfs):
        assert not o.fds_extra
    assert p.devices[0].statistics_start == 5.0 and p.devices[0].output is False and p.devices[0].spatial_statistic == "MEAN"
    out = FdsWriter().to_string(p)
    dev = _line(out, "&DEVC")
    for tok in ("SPATIAL_STATISTIC='MEAN'", "STATISTICS_START=5.0", "POINTS=10", "OUTPUT=.FALSE.", "DEPTH=0.01"):
        assert tok in dev
    circ = [l for l in out.splitlines() if l.startswith("&VENT") and "RADIUS" in l][0]
    assert "XB=" not in circ and "XYZ=0.5,0.5,0.0" in circ
    assert "CELL_CENTERED=.TRUE." in _line(out, "&BNDF")


def test_particle_init_and_surface_keywords_are_typed_not_extras(tmp_path):
    src = tmp_path / "in.fds"
    src.write_text("&HEAD CHID='t' /\n&MESH IJK=10,10,10, XB=0,1,0,1,0,1 /\n"
                   "&PART ID='G', STATIC=.TRUE., DRAG_COEFFICIENT=2.8, QUANTITIES='PARTICLE TEMPERATURE','PARTICLE MASS', ORIENTATION=0,0,1, SPEC_ID='WATER VAPOR', N_STRATA=3 /\n"
                   "&INIT ID='i', XB=0,1,0,1,0,1, PART_ID='G', N_PARTICLES_PER_CELL=1, DRY=.TRUE., MASS_PER_VOLUME=0.5, HEIGHT=0.3, DT_INSERT=2., UVW=1,0,0 /\n"
                   "&SURF ID='S', LENGTH=0.5, SURFACE_VOLUME_RATIO=9770., MOISTURE_CONTENT=0.06, TAU_MF=5., RAMP_EF='r', REFERENCE_HEAT_FLUX=25,50 /\n&TAIL /\n")
    p = FdsParser().parse(str(src))
    assert not p.particles[0].fds_extra and not p.inits[0].fds_extra
    assert p.particles[0].quantities == ["PARTICLE TEMPERATURE", "PARTICLE MASS"] and p.particles[0].n_strata == 3
    assert p.surfaces[0].fds_extra == {"REFERENCE_HEAT_FLUX": "25,50"}          # a list stays verbatim
    out = FdsWriter().to_string(p)
    for tok in ("STATIC=.TRUE.", "DRAG_COEFFICIENT=2.8", "SPEC_ID='WATER VAPOR'"):
        assert tok in _line(out, "&PART")
    for tok in ("N_PARTICLES_PER_CELL=1", "DRY=.TRUE.", "MASS_PER_VOLUME=0.5", "DT_INSERT=2.0", "UVW=1.0,0.0,0.0"):
        assert tok in _line(out, "&INIT")
    for tok in ("LENGTH=0.5", "SURFACE_VOLUME_RATIO=9770", "TAU_MF=5.0", "RAMP_EF='r'", "REFERENCE_HEAT_FLUX=25,50"):
        assert tok in _line(out, "&SURF")
