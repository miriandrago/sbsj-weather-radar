"""Rebuild the two scan comparison from the March CAPPI arrays."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib.colors import ListedColormap, BoundaryNorm
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

from radar import march, core_metrics, RADIUS

FIGURE = Path(__file__).resolve().parent / "figures" / "sbsj-echo.png"


def draw():
    geometry, fields, scans = march()
    x, y, _ = geometry
    ink, muted, bg = "#112c40", "#3f5a69", "#eef2f4"
    cmap = ListedColormap(["#d3e8e9", "#97cbd2", "#50a5b6", "#187a94",
                           "#ffcc63", "#f39340", "#de593f", "#9c3159", "#62214c"])
    cmap.set_bad(bg)
    levels = [-100, 20, 30, 35, 40, 45, 50, 55, 60, 100]
    norm = BoundaryNorm(levels, cmap.N)
    fig = plt.figure(figsize=(11, 6.45), facecolor="white")
    fig.text(.053, .947, "São José dos Campos  /  17 March 2020", fontsize=16,
             color=ink, weight="bold", va="center")
    fig.text(.949, .947, "São Roque radar   ·   3 km CAPPI", ha="right",
             va="center", fontsize=10.5, color=muted)
    for i, scan in enumerate(scans):
        left = .054 + i*.456
        ax = fig.add_axes([left, .215, .403, .565])
        im = ax.pcolormesh(x, y, np.ma.masked_invalid(fields[i]), norm=norm,
                          cmap=cmap, shading="nearest")
        ax.set(xlim=(-14, 21), ylim=(-1.9, 32), aspect="equal", xticks=[-10, 0, 10, 20],
               yticks=[0, 10, 20, 30])
        ax.tick_params(axis="both", labelsize=8, length=2, colors=muted)
        for spine in ax.spines.values():
            spine.set_color("#bfced4")
        ax.add_patch(Circle((0, 0), RADIUS, fill=False, ec=ink,
                            ls=(0,(4,3)), lw=1.5, zorder=3))
        ax.text(-12.9, 13.3, "20 km", fontsize=9.2, weight="bold", color=ink)
        ax.scatter(0, 0, marker="+", color=ink, linewidth=2.4, s=95)
        ax.text(1.1, -.55, "SBSJ", fontsize=9.4, color=ink, weight="bold")
        n, = np.flatnonzero(scan.touches)
        cx, cy = scan.centres[n]
        metrics = core_metrics(scan, geometry)
        ex, ey = metrics["x"], metrics["y"]
        ax.scatter(cx, cy, s=68, color="white", edgecolor=ink, lw=1.9, zorder=6)
        ax.scatter(ex, ey, s=48, marker="D", color=ink, edgecolor="white", lw=1.15, zorder=6)
        for px, py, tx, ty, label in (
            (cx, cy, -11.9, cy+4.2, f"Centre  {metrics['centroid_km']:.1f} km"),
            (ex, ey, 10.0, ey-4.7, f"Edge  {metrics['nearest_km']:.1f} km")
        ):
            ax.annotate(label, xy=(px, py), xytext=(tx,ty), fontsize=9.2, color=ink,
                        va="center", ha="left", weight="bold", zorder=5,
                        bbox=dict(boxstyle="round,pad=.32", fc="white", ec="none", alpha=.95),
                        arrowprops=dict(arrowstyle="-", lw=1.1, color=ink, shrinkB=3))
        ax.set_title(["20:20 UTC", "20:30 UTC"][i], weight="bold", fontsize=12.2,
                     loc="left", color=ink, pad=10)
        ax.set_title(f"{metrics['pixels_inside']} pixels inside 20 km", loc="right",
                     pad=10, fontsize=10, color=muted)
        ax.set_xlabel("East of airport (km)", labelpad=3, fontsize=9, color=muted)
        if not i:
            ax.set_ylabel("North of airport (km)", labelpad=4, fontsize=9, color=muted)
    bar = fig.colorbar(im, cax=fig.add_axes([.91,.216,.014,.561]), ticks=levels[1:-1])
    bar.outline.set_visible(False)
    bar.ax.tick_params(labelsize=8.5, length=2, color=muted)
    bar.ax.set_title("dBZ", size=9, pad=9, color=ink)
    keys = [Line2D([],[],color=ink,lw=1.4,ls="--",label="20 km radius"),
            Line2D([],[],color=ink,ls="",marker="o",mfc="white",mew=1.5,label="Core centroid"),
            Line2D([],[],color=ink,ls="",marker="D",markersize=5.8,label="Nearest core pixel"),
            Patch(fc=bg,ec="#ccd7dd",label="No usable value")]
    fig.legend(handles=keys,loc="lower center",bbox_to_anchor=(.49,.071),
               ncol=4,frameon=False,fontsize=9.6,labelcolor=ink,handletextpad=.55)
    fig.text(.5,.035,"Core threshold ≥ 40 dBZ    ·    Northern sector shown    ·    Source  DECEA / INPE, CC BY 4.0",
             ha="center",fontsize=8.8,color=muted)
    FIGURE.parent.mkdir(exist_ok=True)
    fig.savefig(FIGURE, dpi=155, facecolor="white")
    plt.close(fig)
    return FIGURE


if __name__ == "__main__":
    draw()
