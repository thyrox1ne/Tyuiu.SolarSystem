import time
import streamlit as st
import matplotlib.pyplot as plt

from data import PLANET_NAMES, PLANETS_DATA
from sim_cache import get_cached_simulation
from visualization import build_planet_figure

st.title("Симуляция орбитального движения планет Солнечной системы")

st.write(
    "Интерактивная модель движения планет в гравитационном поле Солнца. "
    "Расчёты выполняются в астрономических единицах (1 а.е., 1 год, GM = 4π²) "
    "по реальным параметрам перигелия и эксцентриситета с использованием метода Рунге–Кутты."
)

col_plot, col_ctrl = st.columns([1.45, 1.0], gap="large")

with col_ctrl:
    st.subheader("Параметры симуляции")
    planet_name = st.selectbox("Выберите планету", PLANET_NAMES, index=2)
    default_rmax = float(PLANETS_DATA[planet_name]["rmax"])

    n_periods = st.slider("Длительность (в оборотах планеты)", 0.5, 3.0, 1.2, step=0.1)
    rmax_au = st.slider(
        "Масштаб осей (а.е.)",
        min_value=0.3,
        max_value=round(default_rmax * 2.0, 2),
        value=default_rmax,
        step=0.05,
    )
    show_ref_circle = st.checkbox("Показать опорную окружность r = a", value=True)
    show_radius_vector = st.checkbox("Показать радиус-вектор r(t)", value=True)

    sim = get_cached_simulation(planet_name, n_periods=n_periods, points_per_period=240)
    total_frames = len(sim.t_years)

    frame_idx = st.slider(
        "Кадр траектории",
        min_value=0,
        max_value=total_frames - 1,
        value=total_frames - 1,
    )
    play_anim = st.button("▶ Запустить анимацию орбиты", use_container_width=True)

    st.markdown("#### Сводка по планете")
    st.write(f"**Планета:** {sim.planet_name}")
    st.write(f"**Перигелий Rₚ:** {sim.rp_au:.4f} а.е.")
    st.write(f"**Афелий Rₐ:** {sim.ra_au:.4f} а.е.")
    st.write(f"**Эксцентриситет e:** {sim.e:.4f}")
    st.write(f"**Период T:** {sim.period_years:.2f} земн. лет")

with col_plot:
    plot_slot = st.empty()

    if play_anim:
        stride = max(1, total_frames // 90)
        for idx in range(0, total_frames, stride):
            fig = build_planet_figure(
                sim,
                frame_idx=idx,
                rmax_au=rmax_au,
                show_ref_circle=show_ref_circle,
                show_radius_vector=show_radius_vector,
            )
            plot_slot.pyplot(fig, use_container_width=True)
            plt.close(fig)
            time.sleep(0.02)

    fig = build_planet_figure(
        sim,
        frame_idx=frame_idx,
        rmax_au=rmax_au,
        show_ref_circle=show_ref_circle,
        show_radius_vector=show_radius_vector,
    )
    plot_slot.pyplot(fig, use_container_width=True)
    plt.close(fig)