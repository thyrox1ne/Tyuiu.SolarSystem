import streamlit as st
from data import create_planet
from simulation import simulate_planet, PlanetSimulationResult


@st.cache_data
def get_cached_simulation(
    planet_name: str,
    n_periods: float,
    points_per_period: int,
) -> PlanetSimulationResult:
    body = create_planet(planet_name)
    return simulate_planet(
        body,
        n_periods=n_periods,
        points_per_period=points_per_period,
    )