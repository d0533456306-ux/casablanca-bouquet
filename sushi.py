from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.animation import FuncAnimation, PillowWriter

TEXT_ABOVE_BOY = "hadi"

fig, ax = plt.subplots(figsize=(9, 6))
fig.patch.set_facecolor("#071a2b")
ax.set_facecolor("#071a2b")
ax.set_xlim(-7, 7)
ax.set_ylim(-4.5, 5.2)
ax.set_aspect("equal")
ax.axis("off")

# Background bubbles
rng = np.random.default_rng(11)
bx = rng.uniform(-6.5, 6.5, 45)
by = rng.uniform(-4.2, 4.9, 45)
bs = rng.uniform(10, 48, 45)
b_speed = rng.uniform(0.015, 0.045, 45)

appear_frame = 10
swim_start = 18
total_frames = 160  # Slow straight pass across the screen


def draw_boy_from_back(axis, x: float = 0.0, y: float = -0.4, zorder: int = 8) -> None:
    # Legs (black pants)
    axis.plot(
        [x - 0.24, x - 0.28], [y - 0.75, y - 1.75],
        color="#111317", linewidth=8.5, solid_capstyle="round", zorder=zorder
    )
    axis.plot(
        [x + 0.24, x + 0.28], [y - 0.75, y - 1.75],
        color="#111317", linewidth=8.5, solid_capstyle="round", zorder=zorder
    )

    # Shoes
    axis.add_patch(patches.Ellipse((x - 0.34, y - 1.82), 0.42, 0.2, facecolor="#0b0d10", zorder=zorder))
    axis.add_patch(patches.Ellipse((x + 0.34, y - 1.82), 0.42, 0.2, facecolor="#0b0d10", zorder=zorder))

    # Torso (black clothes)
    torso = patches.FancyBboxPatch(
        (x - 0.52, y - 0.85), 1.04, 1.25,
        boxstyle="round,pad=0.05,rounding_size=0.22",
        facecolor="#14171d", edgecolor="#2a2f3a", linewidth=1.2, zorder=zorder
    )
    axis.add_patch(torso)

    # Arms (seen from behind)
    axis.plot(
        [x - 0.58, x - 0.88], [y + 0.15, y - 0.65],
        color="#14171d", linewidth=7.5, solid_capstyle="round", zorder=zorder
    )
    axis.plot(
        [x + 0.58, x + 0.88], [y + 0.15, y - 0.65],
        color="#14171d", linewidth=7.5, solid_capstyle="round", zorder=zorder
    )

    # Neck and back of head
    axis.add_patch(patches.Rectangle((x - 0.15, y + 0.35), 0.3, 0.24, facecolor="#d9a57e", zorder=zorder))
    axis.add_patch(
        patches.Circle((x, y + 1.08), 0.58, facecolor="#d9a57e", edgecolor="#b8845e", linewidth=1.0, zorder=zorder + 1)
    )

    # Black hair
    hair = patches.Wedge((x, y + 1.12), 0.63, -25, 205, facecolor="#0c0e12", zorder=zorder + 2)
    axis.add_patch(hair)
    hair_nape = patches.FancyBboxPatch(
        (x - 0.52, y + 0.72), 1.04, 0.42,
        boxstyle="round,pad=0.02,rounding_size=0.2",
        facecolor="#0c0e12", edgecolor="none", zorder=zorder + 2
    )
    axis.add_patch(hair_nape)

    # Name written above him
    axis.text(
        x, y + 2.45, TEXT_ABOVE_BOY,
        ha="center", va="center",
        fontsize=20, fontweight="bold", color="#f8fafc", zorder=12
    )


def draw_big_orca(axis, cx: float, cy: float, scale: float = 1.55, alpha: float = 1.0, zorder: int = 3) -> None:
    # Body (facing right)
    body_x = np.array([-1.55, -1.05, -0.35, 0.55, 1.25, 1.62, 1.25, 0.55, -0.35, -1.05, -1.55]) * scale + cx
    body_y = np.array([0.05, 0.36, 0.54, 0.46, 0.25, 0.00, -0.22, -0.36, -0.32, -0.16, 0.05]) * scale + cy
    axis.fill(body_x, body_y, facecolor="#10151d", edgecolor="#334155", linewidth=1.2, alpha=alpha, zorder=zorder)

    # White belly
    belly_x = np.array([-0.82, -0.22, 0.62, 1.28, 0.62, -0.22, -0.82]) * scale + cx
    belly_y = np.array([-0.10, -0.28, -0.32, -0.09, -0.04, -0.02, -0.10]) * scale + cy
    axis.fill(belly_x, belly_y, facecolor="#f1f5f9", alpha=alpha, zorder=zorder + 0.1)

    # Eye patch
    eye_patch = patches.Ellipse(
        (cx + 0.88 * scale, cy + 0.16 * scale),
        0.38 * scale, 0.16 * scale,
        angle=12, facecolor="#f1f5f9", alpha=alpha, zorder=zorder + 0.2
    )
    axis.add_patch(eye_patch)

    # Dorsal fin
    dorsal_x = np.array([-0.18, 0.18, -0.42]) * scale + cx
    dorsal_y = np.array([0.46, 0.46, 1.22]) * scale + cy
    axis.fill(dorsal_x, dorsal_y, facecolor="#10151d", alpha=alpha, zorder=zorder)

    # Tail fluke
    tail_x = np.array([-1.42, -2.05, -1.72, -2.05, -1.42]) * scale + cx
    tail_y = np.array([0.02, 0.54, 0.00, -0.48, 0.02]) * scale + cy
    axis.fill(tail_x, tail_y, facecolor="#10151d", alpha=alpha, zorder=zorder)

    # Pectoral fin
    fin_x = np.array([0.40, 0.02, 0.64]) * scale + cx
    fin_y = np.array([-0.15, -0.68, -0.26]) * scale + cy
    axis.fill(fin_x, fin_y, facecolor="#1e293b", alpha=alpha, zorder=zorder + 0.2)


def update(frame: int) -> None:
    ax.clear()
    ax.set_facecolor("#071a2b")
    ax.set_xlim(-7, 7)
    ax.set_ylim(-4.5, 5.2)
    ax.set_aspect("equal")
    ax.axis("off")

    # Slow rising bubbles
    cur_by = -4.2 + np.mod(by + 4.2 + frame * b_speed, 9.1)
    ax.scatter(bx, cur_by, s=bs, facecolors="none", edgecolors="#7dd3fc", alpha=0.3, linewidth=1.0, zorder=1)

    # Boy in the foreground (seen from behind) so the orca passes behind him
    draw_boy_from_back(ax, x=0.0, y=-0.4, zorder=8)

    # Big orca suddenly appears at the left edge and swims straight across
    if frame >= appear_frame:
        start_x = -6.2
        end_x = 9.5
        swim_y = 0.35

        if frame < swim_start:
            pop_t = (frame - appear_frame) / max(1, swim_start - appear_frame)
            orca_x = start_x
            orca_alpha = min(1.0, pop_t * 1.6)
            splash = patches.Circle(
                (start_x + 0.8, swim_y),
                0.4 + pop_t * 2.2,
                facecolor="none", edgecolor="#bae6fd",
                linewidth=2.5 * (1 - pop_t), alpha=1 - pop_t, zorder=6
            )
            ax.add_patch(splash)
        else:
            u = np.clip((frame - swim_start) / float(total_frames - swim_start), 0.0, 1.0)
            orca_x = start_x + (end_x - start_x) * u
            orca_alpha = 1.0

        orca_y = swim_y + 0.08 * np.sin(frame * 0.12)
        draw_big_orca(ax, orca_x, orca_y, scale=1.55, alpha=orca_alpha, zorder=3)


def main() -> None:
    anim = FuncAnimation(fig, update, frames=total_frames, interval=70, blit=False)
    output_path = Path(__file__).resolve().parent / "orca_behind_hadi.gif"
    anim.save(output_path, writer=PillowWriter(fps=16), dpi=120)
    plt.close(fig)
    print(f"Saved animation to: {output_path}")


if __name__ == "__main__":
    main()
