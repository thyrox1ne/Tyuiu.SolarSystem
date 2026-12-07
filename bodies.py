from dataclasses import dataclass
import numpy as np


@dataclass
class Body:
    name: str
    rp: float          # расстояние в перигелии (а.е.)
    e: float           # эксцентриситет
    omega_deg: float   # ориентация / начальный угол (градусы)
    color: str
    rmax: float        # рекомендуемый масштаб отображения (а.е.)
    r: float = 1.0
    v: float = 1.0     # в безразмерных единицах (а.е. / год)
    phi: float = 0.0
    a_angle: float = 0.0
    p: float = 1.0
    phi0: float = 0.0
    vp: float = 1.0
    ra: float = 1.0
    semi_major: float = 1.0
    semi_minor: float = 1.0
    period: float = 1.0
    energy: float = 0.0
    ang_momentum: float = 0.0