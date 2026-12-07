import numpy as np
from scipy.integrate import solve_ivp
from bodies import Body

PI = np.pi
GM = (2.0 * PI) ** 2        # 1 а.е.^3 / год^2 (период Земли при R=1 а.е. равен 1 году)
V_KM_S_PER_UNIT = 29.785 / np.sqrt(GM)


def configure_orbit_from_rp_e(body: Body) -> Body:
    """Задаёт начальные условия по расстоянию в перигелии и эксцентриситету."""
    rp = float(body.rp)
    e = float(body.e)
    phi = np.deg2rad(float(body.omega_deg))
    a_angle = 0.0  # в перигелии скорость перпендикулярна радиус-вектору

    vp = np.sqrt((1.0 + e) * GM / rp)
    body.r = rp
    body.v = vp
    body.phi = phi
    body.a_angle = a_angle

    body.ang_momentum = body.v * body.r * np.cos(body.a_angle)
    body.energy = 0.5 * (body.v ** 2) - GM / abs(body.r)
    body.p = (body.ang_momentum ** 2) / GM

    if abs(body.energy) > 1e-10:
        body.semi_major = GM / (-2.0 * body.energy)
        body.semi_minor = np.sqrt(body.p * abs(body.semi_major))
        body.period = 2.0 * PI * body.semi_major * body.semi_minor / abs(body.ang_momentum)
    else:
        body.semi_major = np.inf
        body.semi_minor = np.inf
        body.period = np.inf

    body.vp = vp
    body.ra = body.p / (1.0 - e) if abs(1.0 - e) > 1e-10 else np.inf
    body.phi0 = 0.0 if e < 1e-10 else phi
    return body


def _rhs(_t: float, state: list[float]) -> list[float]:
    x, y, vx, vy = state
    r3 = np.hypot(x, y) ** 3
    return [vx, vy, -GM * x / r3, -GM * y / r3]


def integrate_body(body: Body, t_max: float, rtol: float = 1e-6, atol: float = 1e-10):
    """Интегрирует движение планеты в декартовых координатах (а.е.) по времени (годы)."""
    start_state = [
        body.r * np.cos(body.phi),
        body.r * np.sin(body.phi),
        -body.v * np.sin(body.phi - body.a_angle),
        body.v * np.cos(body.phi - body.a_angle),
    ]
    return solve_ivp(
        _rhs,
        (0.0, float(t_max)),
        start_state,
        method="RK45",
        rtol=rtol,
        atol=atol,
        dense_output=True,
    )