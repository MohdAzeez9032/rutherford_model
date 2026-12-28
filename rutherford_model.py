import matplotlib
matplotlib.use("TkAgg")
import numpy as np

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.lines import Line2D
from matplotlib.gridspec import GridSpec

# Constants
k = 8.99e9
e = 1.6e-19
m_alpha = 6.64e-27

print("=" * 40)
print("    Rutherford scattering")
print("   choose target nucleus")
print("=" * 40)

elements = {
    '1': ('gold', 79),
    '2': ('silver', 47),
    '3': ('copper', 29),
    '4': ('carbon', 6),
    '5': ('platinum', 78),
    '6': ('zinc', 30),
    '7': ('iron', 26),
    '8': ('lead', 82),
    '9': ('uranium', 92),
    '10': ('hydrogen', 1),
    '11': ('aluminium', 13),
}

for key, (n, z) in elements.items():
    print(f" {key:>2}. {n:<12} Z={z}")

print("=" * 40)
choice = input("Enter number: ").strip()

if choice not in elements:
    raise ValueError("Invalid choice.")

name, z = elements[choice]
print(f"\nSimulating {name} (Z={z})...")

E_MeV = 7.7
E_J = E_MeV * 1e6 * e
v0 = np.sqrt(2 * E_J / m_alpha)

b_values = np.linspace(1e-15, 8e-14, 30)


def simulate(b, v0, z):
    """Simulate one alpha-particle trajectory with impact parameter b."""
    x = -8e-14
    y = b
    vx = v0
    vy = 0.0
    dt = 5e-23

    xs = [x]
    ys = [y]

    for _ in range(8000):
        r = np.sqrt(x**2 + y**2)

        if r < 1e-17:
            break

        F = k * (2 * e) * (z * e) / (r**2)
        Fx = F * x / r
        Fy = F * y / r

        vx += (Fx / m_alpha) * dt
        vy += (Fy / m_alpha) * dt
        x += vx * dt
        y += vy * dt

        xs.append(x)
        ys.append(y)

        if x > 2e-14:
            break
        if x < -9e-14:
            break

    final_angle = np.degrees(np.arctan2(vy, vx))
    return xs, ys, (vx > 0), final_angle


print("Precalculating trajectories ...")

all_traj = []
bounced = 0
total = 0

for b in b_values:
    for signed_b in (b, -b):
        xs, ys, passed, final_angle = simulate(signed_b, v0, z)
        all_traj.append(
            {
                "b": signed_b,
                "xs": xs,
                "ys": ys,
                "passed": passed,
                "angle": final_angle,
            }
        )

        total += 1

        if not passed:
            bounced += 1

print(f"Done! {total} particles simulated.")
print(f"Deflected by more than 90 degrees: {bounced}")

# ---------------------------------------------------------------------------
# Layout: animation on the left, graphs on the right
# ---------------------------------------------------------------------------
fig = plt.figure(figsize=(16, 8))
fig.patch.set_facecolor("#0d0f1a")

grid = GridSpec(
    2, 2,
    figure=fig,
    width_ratios=[1.6, 1.0],
    height_ratios=[1.0, 1.0],
    wspace=0.28,
    hspace=0.38,
)

ax = fig.add_subplot(grid[:, 0])
ax_scatter = fig.add_subplot(grid[0, 1])
ax_histogram = fig.add_subplot(grid[1, 1])

for current_axis in (ax, ax_scatter, ax_histogram):
    current_axis.set_facecolor("#0d0f1a")
    current_axis.tick_params(colors="gray")

    for spine in ("top", "right"):
        current_axis.spines[spine].set_visible(False)

    for spine in ("bottom", "left"):
        current_axis.spines[spine].set_color("#333333")

fig.subplots_adjust(left=0.06, right=0.97, top=0.92, bottom=0.08)

# Main animation axis
ax.set_xlim(-9e-14, 3e-14)
ax.set_ylim(-9e-14, 9e-14)
ax.set_aspect("equal", adjustable="box")

ax.set_title(
    f"Rutherford Scattering — {name.capitalize()} (Z={z})\n"
    f"Alpha particles at {E_MeV:.1f} MeV",
    color="white",
    fontsize=12,
)

ax.set_xlabel("x (m)", color="gray")
ax.set_ylabel("y (m)", color="gray")

ax.axvline(0, color="#e8b84b", linewidth=3)
ax.text(0.2e-14, 8e-14, f"{name.capitalize()} foil",
        color="#e8b84b", fontsize=8)

ax.plot(0, 0, "o", color="#e8b84b", markersize=20, zorder=10)

ax.text(
    0.3e-14,
    -0.8e-14,
    f"{name.capitalize()[:2].upper()}\nZ={z}",
    color="#e8b84b",
    fontsize=8,
    ha="center",
)

ax.annotate(
    "",
    xy=(-7e-14, 0),
    xytext=(-9e-14, 0),
    arrowprops=dict(arrowstyle="->", color="#ffffff", alpha=0.2, lw=1.5),
)

ax.text(-8.8e-14, 0.5e-14, "alpha beam",
        color="#ffffff", alpha=0.35, fontsize=8)

stats_text = ax.text(
    -8.8e-14, 7e-14, "",
    color="white", fontsize=10, family="monospace",
    verticalalignment="top",
)

bounce_text = ax.text(
    -8.8e-14, -5e-14, "",
    color="#f05070", fontsize=11, family="monospace",
    verticalalignment="top",
)

# Scatter graph: final direction versus impact parameter
ax_scatter.set_title("Scattering Angle vs. Impact Parameter",
                     color="white", fontsize=11)
ax_scatter.set_xlabel("Impact parameter, b (m)", color="gray")
ax_scatter.set_ylabel("Final direction (degrees)", color="gray")
ax_scatter.set_xlim(-8.5e-14, 8.5e-14)   # b is signed, so show both sides
ax_scatter.set_ylim(-180, 180)
ax_scatter.axhline(90, color="#f05070", linestyle="--", alpha=0.6)
ax_scatter.axhline(-90, color="#f05070", linestyle="--", alpha=0.6)
ax_scatter.grid(True, alpha=0.15)

scatter_forward, = ax_scatter.plot(
    [], [], "o", color="#4af0c0", markersize=5, label="Passed through"
)
scatter_bounced, = ax_scatter.plot(
    [], [], "o", color="#f05070", markersize=5, label="Deflected > 90°"
)

ax_scatter.legend(
    facecolor="#0d0f1a", labelcolor="white", fontsize=8, loc="upper right"
)

# Histogram: distribution of final directions
ax_histogram.set_title("Distribution of Final Directions",
                       color="white", fontsize=11)
ax_histogram.set_xlabel("Final direction (degrees)", color="gray")
ax_histogram.set_ylabel("Number of particles", color="gray")
ax_histogram.set_xlim(-180, 180)
ax_histogram.set_ylim(0, 1)
ax_histogram.grid(True, alpha=0.15)

N_BINS = 24
bin_edges = np.linspace(-180, 180, N_BINS + 1)
bin_width = bin_edges[1] - bin_edges[0]
hist_bars = ax_histogram.bar(
    bin_edges[:-1],
    np.zeros(N_BINS),
    width=bin_width,
    align="edge",
    color="#4af0c0",
    alpha=0.75,
    edgecolor="#0d0f1a",
)

# Trajectory lines (one per particle)
lines = []
for _ in all_traj:
    line, = ax.plot([], [], linewidth=1)
    lines.append(line)

particle_dot, = ax.plot([], [], "o", color="#ffffff", markersize=5, zorder=11)

legend_elements = [
    Line2D([0], [0], color="#4af0c0", label="Passed through"),
    Line2D([0], [0], color="#f05070", label="Deflected > 90°"),
]

ax.legend(
    handles=legend_elements,
    facecolor="#0d0f1a",
    labelcolor="white",
    fontsize=9,
    loc="upper right",
)

# ---------------------------------------------------------------------------
# Animation
# ---------------------------------------------------------------------------
FRAMES_PER_PARTICLE = 10          # raise for a slower animation
total_particles = len(all_traj)
total_frames = total_particles * FRAMES_PER_PARTICLE + 1

state = {"done": 0}               # how many trajectories are already finalized


def refresh_panels(done):
    """Update scatter, histogram and stats. Called once per finished particle."""
    finished = all_traj[:done]
    passed = [t for t in finished if t["passed"]]
    bounced_list = [t for t in finished if not t["passed"]]

    scatter_forward.set_data([t["b"] for t in passed],
                             [t["angle"] for t in passed])
    scatter_bounced.set_data([t["b"] for t in bounced_list],
                             [t["angle"] for t in bounced_list])

    counts, _ = np.histogram([t["angle"] for t in finished],
                             bins=N_BINS, range=(-180, 180))
    for bar, count in zip(hist_bars, counts):
        bar.set_height(count)
    ax_histogram.set_ylim(0, max(counts.max(), 1) * 1.15)

    n = max(done, 1)
    stats_text.set_text(
        f"Particle fired : {done:3d}\n"
        f"Passed through : {len(passed):3d}\n"
        f"Deflected >90° : {len(bounced_list):3d}"
    )
    bounce_text.set_text(
        f"Large-deflection rate in this sample: "
        f"{len(bounced_list) / n * 100:.1f}%\n"
        f"(Rutherford observed ~0.012%)"
    )


def update(frame):
    particle_index = frame // FRAMES_PER_PARTICLE
    step = frame % FRAMES_PER_PARTICLE
    done = min(particle_index, total_particles)

    # Finalize any newly completed trajectories (once each)
    if state["done"] < done:
        for i in range(state["done"], done):
            t = all_traj[i]
            lines[i].set_data(t["xs"], t["ys"])
            lines[i].set_color("#4af0c0" if t["passed"] else "#f05070")
            lines[i].set_alpha(0.5)
        state["done"] = done
        refresh_panels(done)

    # Animation finished
    if particle_index >= total_particles:
        particle_dot.set_data([], [])
        return []

    # Animate only the current particle
    current = all_traj[particle_index]
    n_pts = len(current["xs"])
    show_up_to = max(1, int((step + 1) / FRAMES_PER_PARTICLE * n_pts))

    lines[particle_index].set_data(current["xs"][:show_up_to],
                                   current["ys"][:show_up_to])
    lines[particle_index].set_color(
        "#4af0c0" if current["passed"] else "#f05070"
    )
    lines[particle_index].set_alpha(1.0)

    particle_dot.set_data([current["xs"][show_up_to - 1]],
                          [current["ys"][show_up_to - 1]])
    return []


animation = FuncAnimation(
    fig,
    update,
    frames=total_frames,
    interval=30,
    blit=False,
    repeat=False,                 # stop after the last frame
    cache_frame_data=False,
)

plt.show()