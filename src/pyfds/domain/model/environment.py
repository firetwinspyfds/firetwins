"""Initial conditions and wind profiles."""
from __future__ import annotations

from .base import FdsEntity


from typing import List, Optional, Tuple


class Init(FdsEntity):
    """&INIT namelist — initial conditions in a region."""
    name: str = "DefaultInit"
    x_min: float = 0.0; x_max: float = 1.0
    y_min: float = 0.0; y_max: float = 1.0
    z_min: float = 0.0; z_max: float = 1.0
    no_xb: bool = False                                          # the source gave neither XB nor XYZ: FDS then uses the whole domain, so no XB is written
    temperature: Optional[float] = None
    density: Optional[float] = None
    spec_id: Optional[str] = None
    mass_fraction: Optional[float] = None
    part_id: Optional[str] = None
    n_particles: Optional[int] = None
    n_particles_pua: Optional[float] = None
    n_particles_per_cell: Optional[int] = None    # N_PARTICLES_PER_CELL
    dry: Optional[bool] = None                    # DRY - region is dry (vegetation fuel moisture is not taken from the surroundings)
    mass_per_volume: Optional[float] = None       # MASS_PER_VOLUME (kg/m3) of a particle cloud
    mass_per_time: Optional[float] = None         # MASS_PER_TIME (kg/s)
    height: Optional[float] = None                # HEIGHT (m) of a cone or cylinder shape
    dt_insert: Optional[float] = None             # DT_INSERT (s) - interval of repeated particle insertion
    uvw: Optional[Tuple[float, float, float]] = None   # UVW - initial velocity
    cell_centered: Optional[bool] = None          # CELL_CENTERED - place particles at cell centres
    mult_id: Optional[str] = None                 # MULT_ID - replicate the region with a &MULT
    # Phase 1 additions
    shape: str = "BLOCK"                                        # BLOCK, SPHERE, CONE, RING
    radius: Optional[float] = None                              # sphere/cone/ring radius
    xyz_center: Optional[Tuple[float, float, float]] = None     # center for SPHERE/RING shape
    # Multi-species initial conditions (parallel lists; FDS SPEC_ID(N), MASS_FRACTION(N))
    spec_ids: Optional[List[str]] = None
    mass_fractions: Optional[List[float]] = None


class WindProfile(FdsEntity):
    """&WIND namelist — atmospheric boundary layer wind profile for outdoor fire modeling."""
    name: str = "DefaultWind"
    speed: float = 0.0                          # reference wind speed (m/s)
    direction: float = 270.0                    # wind direction (degrees from North, 270=Westerly)
    z_ref: float = 10.0                         # reference height (m)
    z0: Optional[float] = None                  # aerodynamic roughness length (m)
    l: Optional[float] = None                   # Obukhov length (m, stability parameter)
    ustar: Optional[float] = None               # U_STAR (m/s) friction velocity; with no SPEED FDS derives the profile from it
    tmp_ref: Optional[float] = None             # TMP_REF (deg C) reference temperature of the wind profile
    ramp_id: Optional[str] = None               # time-varying speed via RAMP
    latitude: Optional[float] = None            # latitude for Coriolis effects
    ground_level: Optional[float] = None        # GROUND_LEVEL (m) - elevation the profile starts from
    lapse_rate: Optional[float] = None          # LAPSE_RATE (K/m) - temperature change with height
    stratification: Optional[bool] = None       # STRATIFICATION - atmospheric temperature profile on/off
    theta_star: Optional[float] = None          # THETA_STAR (K) - Monin-Obukhov temperature scale
    ramp_direction: Optional[str] = None        # RAMP_DIRECTION_T - direction vs time
    l_inf: Optional[float] = None               # not an FDS &WIND parameter (never written)
