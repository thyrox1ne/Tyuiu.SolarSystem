from dataclasses import dataclass
import numpy as np
from bodies import Body
from physics import configure_orbit_from_rp_e, integrate_body, GM, V_KM_S_PER_UNIT

AU_TO_MLN_KM = 149.5978707


@dataclass
class PlanetSimulationResult:
    planet_name: str
    color: str
    rmax: float
    rp_au: float
    ra_au: float
    e: float
    semi_major_au: float
    semi_minor_au: float
    period_years: float
    speed_kms_perihelion: float
    t_years: np.ndarray
    x_au: np.ndarray
    y_au: np.ndarray
    vx_unit: np.ndarray
    vy_unit: np.ndarray
    r_au: np.ndarray
    speed_kms: np.ndarray
    energy_unit: np.ndarray
    ang_momentum_unit: np.ndarray


def simulate_planet(
    body: Body,
    n_periods: float = 1.5,
    points_per_period: int = 240,
) -> PlanetSimulationResult:
    configure_orbit_from_rp_e(body)
    t_max = max(n_periods * body.period, 0.25)
    sol = integrate_body(body, t_max=t_max)

    n_total = int(np.clip(points_per_period * n_periods, 120, 4000))
    t_grid = np.linspace(0.0, t_max, n_total)
    x, y, vx, vy = sol.sol(t_grid)

    r_au = np.hypot(x, y)
    v_unit = np.hypot(vx, vy)
    speed_kms = v_unit * V_KM_S_PER_UNIT
    energy_unit = 0.5 * (v_unit ** 2) - GM / r_au
    ang_momentum_unit = x * vy - y * vx

    return PlanetSimulationResult(
        planet_name=body.name,
        color=body.color,
        rmax=body.rmax,
        rp_au=float(body.rp),
        ra_au=float(body.ra),
        e=float(body.e),
        semi_major_au=float(body.semi_major),
        semi_minor_au=float(body.semi_minor),
        period_years=float(body.period),
        speed_kms_perihelion=float(body.vp * V_KM_S_PER_UNIT),
        t_years=t_grid,
        x_au=x,
        y_au=y,
        vx_unit=vx,
        vy_unit=vy,
        r_au=r_au,
        speed_kms=speed_kms,
        energy_unit=energy_unit,
        ang_momentum_unit=ang_momentum_unit,
    )