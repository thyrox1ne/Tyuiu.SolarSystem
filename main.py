import matplotlib.pyplot as plt
from data import PLANET_NAMES, create_planet
from simulation import simulate_planet
from visualization import create_planet_scene, update_planet_scene


def choose_planet() -> str:
    print("\nДоступные планеты:")
    for idx, name in enumerate(PLANET_NAMES, start=1):
        print(f"  {idx}. {name}")

    choice = input("\nВведите номер (1-8) или название планеты [по умолчанию Earth]: ").strip()
    if not choice:
        return "Earth"

    if choice.isdigit():
        num = int(choice)
        if 1 <= num <= len(PLANET_NAMES):
            return PLANET_NAMES[num - 1]

    matched = {name.lower(): name for name in PLANET_NAMES}
    if choice.lower() in matched:
        return matched[choice.lower()]

    print("Некорректный ввод, выбрана Earth.")
    return "Earth"


def main() -> None:
    selected_planet = choose_planet()
    body = create_planet(selected_planet)
    sim = simulate_planet(body, n_periods=1.2, points_per_period=250)

    plt.ion()
    fig, ax, trail_line, planet_dot, radius_line = create_planet_scene(sim)
    plt.show(block=False)
    plt.pause(0.1)

    stride = max(1, len(sim.t_years) // 220)
    for idx in range(0, len(sim.t_years), stride):
        if not plt.fignum_exists(fig.number):
            break
        update_planet_scene(fig, ax, trail_line, planet_dot, radius_line, sim, idx)
        plt.pause(0.015)

    if plt.fignum_exists(fig.number):
        update_planet_scene(
            fig, ax, trail_line, planet_dot, radius_line, sim, len(sim.t_years) - 1
        )

    plt.ioff()
    if plt.fignum_exists(fig.number):
        plt.show()


if __name__ == "__main__":
    main()