import numpy as np
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.axes import Axes
from simulation import PlanetSimulationResult


def create_planet_scene(
    sim: PlanetSimulationResult,
    rmax_au: float | None = None,
    show_ref_circle: bool = True,
    show_radius_vector: bool = True,
    bg_color: str = "#FAF7F2",
    text_color: str = "#162447",
) -> tuple[Figure, Axes, object, object, object | None]:
    limit = float(rmax_au if rmax_au is not None else sim.rmax)

    fig, ax = plt.subplots(figsize=(6.8, 6.2), dpi=100)
    fig.patch.set_facecolor(bg_color)
    ax.set_facecolor(bg_color)

    # Опорная окружность радиуса большой полуоси (a): на ней видна разница с эллипсом
    if show_ref_circle and np.isfinite(sim.semi_major_au) and sim.semi_major_au > 0:
        theta = np.linspace(0.0, 2.0 * np.pi, 240)
        ax.plot(
            sim.semi_major_au * np.cos(theta),
            sim.semi_major_au * np.sin(theta),
            linestyle="--",
            linewidth=1.1,
            color="#8D99AE",
            alpha=0.7,
            label=f"Круг r = a ({sim.semi_major_au:.3f} а.е.)",
            zorder=1,
        )

    # Солнце в начале координат
    ax.scatter(
        [0.0],
        [0.0],
        s=180,
        color="#F5B700",
        edgecolors="#C68B00",
        linewidth=1.2,
        label="Sun",
        zorder=5,
    )

    (trail_line,) = ax.plot(
        [sim.x_au[0]],
        [sim.y_au[0]],
        color=sim.color,
        linewidth=2.0,
        alpha=0.85,
        label=f"{sim.planet_name} (траектория)",
        zorder=3,
    )

    radius_line = None
    if show_radius_vector:
        (radius_line,) = ax.plot(
            [0.0, sim.x_au[0]],
            [0.0, sim.y_au[0]],
            linestyle=":",
            linewidth=1.3,
            color=sim.color,
            alpha=0.75,
            label="Радиус-вектор r",
            zorder=2,
        )

    (planet_dot,) = ax.plot(
        [sim.x_au[0]],
        [sim.y_au[0]],
        marker="o",
        markersize=9,
        color=sim.color,
        linestyle="None",
        label=sim.planet_name,
        zorder=6,
    )

    r0 = float(np.hypot(sim.x_au[0], sim.y_au[0]))
    ax.set_xlim(-limit, limit)
    ax.set_ylim(-limit, limit)
    ax.set_aspect("equal")
    ax.grid(True, alpha=0.4, color="#9AA5B1")
    ax.set_xlabel("X (а.е.)", color=text_color)
    ax.set_ylabel("Y (а.е.)", color=text_color)
    ax.tick_params(colors=text_color)
    ax.legend(loc="upper left", framealpha=0.92, facecolor="#FFFFFF", fontsize=8.5)
    ax.set_title(
        f"{sim.planet_name} — Год: 0.00 | r = {r0:.3f} а.е.",
        color=text_color,
        pad=10,
    )

    fig.tight_layout()
    return fig, ax, trail_line, planet_dot, radius_line


def update_planet_scene(
    fig: Figure,
    ax: Axes,
    trail_line,
    planet_dot,
    radius_line,
    sim: PlanetSimulationResult,
    frame_idx: int,
    text_color: str = "#162447",
) -> None:
    idx = min(max(frame_idx, 0), len(sim.t_years) - 1)
    x_cur = float(sim.x_au[idx])
    y_cur = float(sim.y_au[idx])
    r_cur = float(np.hypot(x_cur, y_cur))

    trail_line.set_data(sim.x_au[: idx + 1], sim.y_au[: idx + 1])
    planet_dot.set_data([x_cur], [y_cur])

    if radius_line is not None:
        radius_line.set_data([0.0, x_cur], [0.0, y_cur])

    ax.set_title(
        f"{sim.planet_name} — Год: {sim.t_years[idx]:.2f} | r = {r_cur:.3f} а.е.",
        color=text_color,
        pad=10,
    )
    fig.canvas.draw_idle()
    fig.canvas.flush_events()


def build_planet_figure(
    sim: PlanetSimulationResult,
    frame_idx: int = -1,
    rmax_au: float | None = None,
    show_ref_circle: bool = True,
    show_radius_vector: bool = True,
    bg_color: str = "#FAF7F2",
    text_color: str = "#162447",
) -> Figure:
    fig, ax, trail_line, planet_dot, radius_line = create_planet_scene(
        sim=sim,
        rmax_au=rmax_au,
        show_ref_circle=show_ref_circle,
        show_radius_vector=show_radius_vector,
        bg_color=bg_color,
        text_color=text_color,
    )
    idx = frame_idx if frame_idx >= 0 else len(sim.t_years) - 1
    update_planet_scene(
        fig=fig,
        ax=ax,
        trail_line=trail_line,
        planet_dot=planet_dot,
        radius_line=radius_line,
        sim=sim,
        frame_idx=idx,
        text_color=text_color,
    )
    return fig


def build_kinematics_figure(
    sim: PlanetSimulationResult,
    bg_color: str = "#FAF7F2",
    text_color: str = "#162447",
) -> Figure:
    """Строит два синхронных графика по времени: расстояние r(t) и орбитальную скорость v(t)."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.6, 5.8), dpi=100, sharex=True)
    fig.patch.set_facecolor(bg_color)

    for ax in (ax1, ax2):
        ax.set_facecolor(bg_color)
        ax.grid(True, alpha=0.4, color="#9AA5B1")
        ax.tick_params(colors=text_color)

    # 1. Расстояние до Солнца
    ax1.plot(sim.t_years, sim.r_au, color=sim.color, linewidth=2.0, label="r(t)")
    ax1.axhline(sim.rp_au, color="#2B8A3E", linestyle="--", linewidth=1.0, label=f"Перигелий Rp = {sim.rp_au:.3f} а.е.")
    ax1.axhline(sim.ra_au, color="#C92A2A", linestyle="--", linewidth=1.0, label=f"Афелий Ra = {sim.ra_au:.3f} а.е.")
    ax1.set_ylabel("Расстояние r (а.е.)", color=text_color)
    ax1.set_title(f"{sim.planet_name}: изменение расстояния и скорости во времени", color=text_color, pad=10)
    ax1.legend(loc="upper right", fontsize=8.5, framealpha=0.92, facecolor="#FFFFFF")

    # 2. Орбитальная скорость
    ax2.plot(sim.t_years, sim.speed_kms, color="#162447", linewidth=2.0, label="v(t)")
    ax2.set_xlabel("Время (земные годы)", color=text_color)
    ax2.set_ylabel("Скорость v (км/с)", color=text_color)
    ax2.legend(loc="upper right", fontsize=8.5, framealpha=0.92, facecolor="#FFFFFF")

    fig.tight_layout()
    return fig


def build_conservation_figure(
    sim: PlanetSimulationResult,
    bg_color: str = "#FAF7F2",
    text_color: str = "#162447",
) -> Figure:
    """Строит график относительной погрешности энергии и момента импульса."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.6, 5.2), dpi=100, sharex=True)
    fig.patch.set_facecolor(bg_color)

    for ax in (ax1, ax2):
        ax.set_facecolor(bg_color)
        ax.grid(True, alpha=0.4, color="#9AA5B1")
        ax.tick_params(colors=text_color)

    e0 = sim.energy_unit[0]
    rel_err_e = np.abs((sim.energy_unit - e0) / e0) * 100.0
    l0 = sim.ang_momentum_unit[0]
    rel_err_l = np.abs((sim.ang_momentum_unit - l0) / l0) * 100.0

    ax1.plot(sim.t_years, rel_err_e, color="#D9480F", linewidth=1.8)
    ax1.set_ylabel("Ошибка |ΔE/E₀| (%)", color=text_color)
    ax1.set_title(f"{sim.planet_name}: контроль законов сохранения (метод RK45)", color=text_color, pad=10)

    ax2.plot(sim.t_years, rel_err_l, color="#1864AB", linewidth=1.8)
    ax2.set_xlabel("Время (земные годы)", color=text_color)
    ax2.set_ylabel("Ошибка |ΔL/L₀| (%)", color=text_color)

    fig.tight_layout()
    return fig