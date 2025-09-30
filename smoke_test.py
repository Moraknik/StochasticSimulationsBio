from math import pi
import random
import simulation
import matplotlib.pyplot as plt

g = simulation.PyGrid2(
    M=2,
    areaLen=[30.0, 30.0],
    cellCount=[60, 60],
    isPeriodic=True,
    birthRates=[1.0, 1.0],
    deathRates=[0.4, 0.3],
    ddMatrix=[0.2, 0.0, 0.2, 0.2],
    birthX=[[0.0, 1.0], [0.0, 1.0]],
    birthY=[[0.0, 2.0], [0.0, 2.0]],
    deathX_=[[[0.0, 3.0],[0.0, 3.0]], [[0.0, 3.0],[0.0, 3.0]]],
    deathY_=[[[1.0/(pi*9),0.0],[1.0/(pi*9),0.0]], [[1.0/(pi*9),0.0],[1.0/(pi*9),0.0]]],
    cutoffs=[3.0, 3.0, 3.0, 3.0],
    seed=123,
    rtimeLimit=10.0
)


# --- инициализация популяций ---
Lx, Ly = 30.0, 30.0
for _ in range(100):
    g.spawn_at(0, [random.random() * Lx, random.random() * Ly])
for _ in range(100):
    g.spawn_at(1, [random.random() * Lx, random.random() * Ly])


# --- немного событий ---
g.run_events(2000)


# --- отчёт ---
def as_value(x):
    return x() if callable(x) else x

print("Time (model):", as_value(getattr(g, "time")))
print("Events total:", as_value(getattr(g, "event_count")))
print("Population total:", as_value(getattr(g, "total_population")))

# координаты всех видов без аргументов
# all_coords = g.get_all_particle_coords()   # <— без (0)
# coords0 = all_coords[0] if all_coords else []
# print("Sample coords species 0:", coords0[:5] if coords0 else [])


all_coords = g.get_all_particle_coords()

if not all_coords:
    print("Частиц нет для отрисовки.")
else:
    # Приводим к единому виду: список пар (species_id, coords)
    if isinstance(all_coords, dict):
        items = sorted(all_coords.items())
    else:
        items = list(enumerate(all_coords))

    plt.figure(figsize=(7, 7))
    any_points = False

    for species_id, coords in items:
        if not coords:
            continue
        xs, ys = zip(*coords)  # распакуем список пар в два списка
        plt.scatter(xs, ys, s=8, label=f"Вид {species_id}", alpha=0.8)
        any_points = True

    if not any_points:
        print("Списки видов пустые — нечего рисовать.")
    else:
        plt.gca().set_aspect("equal", adjustable="box")
        plt.xlabel("x")
        plt.ylabel("y")
        plt.title("Координаты частиц по видам")
        plt.legend(loc="best")
        plt.grid(True, linewidth=0.3, alpha=0.5)
        plt.tight_layout()
        plt.show()
