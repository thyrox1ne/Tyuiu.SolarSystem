import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

from data import PLANET_NAMES
from sim_cache import get_cached_simulation
from simulation import AU_TO_MLN_KM
from visualization import build_kinematics_figure, build_conservation_figure

st.title("Численные расчёты и орбитальные показатели")

top_col1, top_col2 = st.columns([1, 1])
with top_col1:
    planet_name = st.selectbox("Планета для анализа", PLANET_NAMES, index=0)
with top_col2:
    n_periods = st.slider("Число периодов расчёта", 1.0, 5.0, 2.0, step=0.5)

sim = get_cached_simulation(planet_name, n_periods=n_periods, points_per_period=300)

r_min = float(np.min(sim.r_au))
r_max = float(np.max(sim.r_au))
v_max = float(np.max(sim.speed_kms))
v_min = float(np.min(sim.speed_kms))
v_mean = float(np.mean(sim.speed_kms))
rel_energy_drift = float(
    np.max(np.abs((sim.energy_unit - sim.energy_unit[0]) / sim.energy_unit[0])) * 100.0
)

col_m1, col_m2, col_m3, col_m4 = st.columns(4)
col_m1.metric("Эксцентриситет (e)", f"{sim.e:.4f}")
col_m2.metric("Перигелий Rₚ", f"{r_min:.4f} а.е.")
col_m3.metric("Макс. скорость", f"{v_max:.2f} км/с")
col_m4.metric("Средняя скорость", f"{v_mean:.2f} км/с")

col_k1, col_k2, col_k3, col_k4 = st.columns(4)
col_k1.metric("Период обращения (T)", f"{sim.period_years:.3f} г.")
col_k2.metric("Афелий Rₐ", f"{r_max:.4f} а.е.")
col_k3.metric("Мин. скорость", f"{v_min:.2f} км/с")
col_k4.metric("Макс. ошибка энергии", f"{rel_energy_drift:.2e} %")

st.subheader("1. Динамика расстояния до Солнца и орбитальной скорости")
fig_kin = build_kinematics_figure(sim)
st.pyplot(fig_kin, use_container_width=True)
plt.close(fig_kin)

st.subheader("2. Проверка законов сохранения энергии и момента импульса")
fig_cons = build_conservation_figure(sim)
st.pyplot(fig_cons, use_container_width=True)
plt.close(fig_cons)

st.subheader("3. Таблица вычисленных точек траектории")
df = pd.DataFrame(
    {
        "Время (годы)": np.round(sim.t_years, 4),
        "X (а.е.)": np.round(sim.x_au, 5),
        "Y (а.е.)": np.round(sim.y_au, 5),
        "Расстояние r (а.е.)": np.round(sim.r_au, 5),
        "Расстояние r (млн км)": np.round(sim.r_au * AU_TO_MLN_KM, 3),
        "Скорость v (км/с)": np.round(sim.speed_kms, 3),
        "Удельная энергия E": np.round(sim.energy_unit, 6),
        "Момент импульса L": np.round(sim.ang_momentum_unit, 6),
    }
)
st.dataframe(df, use_container_width=True, height=280)

csv_bytes = df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Скачать таблицу расчётов (CSV)",
    data=csv_bytes,
    file_name=f"{sim.planet_name.lower()}_orbit_calculations.csv",
    mime="text/csv",
)