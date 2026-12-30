"""Plot the two distributed policy series. Run from a checkout, not a notebook."""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parent
BLUE, RUST, INK, SLATE = "#175681", "#b74714", "#152d40", "#485f70"
plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 11,
        "text.color": INK,
        "xtick.color": SLATE,
        "ytick.color": INK,
        "pdf.fonttype": 42,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "axes.spines.bottom": False,
    }
)


def page(title, note):
    fig = plt.figure(figsize=(12, 12))
    fig.text(0.028, 0.948, title, size=21, weight="bold")
    fig.text(0.03, 0.914, note, color=SLATE, size=12)
    fig.text(
        0.03,
        0.023,
        "Source: Alessandro Chiari, Small Business Incentive Index, v0.2.0.",
        size=10,
        color=SLATE,
    )
    return fig


def save(fig, name):
    out = ROOT / "charts"
    out.mkdir(exist_ok=True)
    fig.savefig(out / (name + ".png"), dpi=180)
    fig.savefig(out / (name + ".pdf"), metadata={"CreationDate": None})
    plt.close(fig)


def rankings(d):
    fig = page(
        "Country rankings by targeting and generosity",
        "Rank of the 2010–2025 mean score. A lower number indicates a higher rank.",
    )
    ax = fig.add_axes([0.19, 0.076, 0.65, 0.77])
    ax.set(
        xlim=(0.5, 31.5),
        ylim=(30.5, -0.5),
        yticks=range(31),
        yticklabels=d.country,
        xticks=[1, 5, 10, 15, 20, 25, 31],
    )
    ax.tick_params(length=0, pad=6, top=True, labeltop=True)
    ax.grid(axis="x", color="#dce4e8")
    ax.set_axisbelow(True)
    y = np.arange(len(d))
    ax.hlines(y, 0.5, 31.5, color="#eaf0f3", lw=0.65)
    ax.hlines(y, d.sbii_t_rank, d.sbii_g_rank, color="#9dafb9", lw=1.8)
    for name, marker, color, col, field, size in [
        ("SBII-T   Targeting", "o", BLUE, 0.89, "sbii_t_rank", 86),
        ("SBII-G   Generosity", "D", RUST, 0.955, "sbii_g_rank", 36),
    ]:
        ax.scatter(
            d[field],
            y,
            label=name,
            s=size,
            marker=marker,
            c=color,
            linewidths=0.7,
            edgecolors="white",
            zorder=4,
        )
        fig.text(col, 0.855, field[5].upper(), ha="center", color=color, weight="bold")
        for i, val in enumerate(d[field]):
            fig.text(
                col,
                0.846 - 0.77 * (i + 0.5) / 31,
                f"{val:g}",
                ha="center",
                va="center",
                color=color,
                size=10,
            )
    ax.legend(
        loc="lower center",
        bbox_to_anchor=(0.5, 1.028),
        frameon=False,
        ncol=2,
        handletextpad=0.2,
        columnspacing=3,
        fontsize=12,
    )
    save(fig, "rankings")


def annual(d, panel):
    fig = page(
        "Small-business incentives across Europe, 2010–2025",
        "Countries are ordered by mean targeting. Compare colours within each panel, not across the two scales.",
    )
    for j, (field, label, colour, upper) in enumerate(
        [
            ("sbii_t", "SBII-T    Targeting  (0 to 1)", BLUE, 1),
            ("sbii_g", "SBII-G    Generosity  (% of turnover)", RUST, 2),
        ]
    ):
        left = 0.19 + 0.409 * j
        ax = fig.add_axes([left, 0.105, 0.383, 0.739])
        values = panel.pivot(index="iso3", columns="year", values=field).loc[d.iso3]
        assert values.shape == (31, 16) and values.min().min() >= 0 and values.max().max() <= upper
        cmap = LinearSegmentedColormap.from_list(field, ["#eff4f7" if not j else "#fff2df", colour])
        mesh = ax.pcolormesh(
            values.to_numpy(), cmap=cmap, vmin=0, vmax=upper, edgecolors="white", linewidths=0.65
        )
        ax.invert_yaxis()
        ax.set_yticks(np.arange(31) + 0.5, labels=d.country if not j else [])
        ax.set_xticks(np.arange(16) + 0.5, labels=[str(v)[-2:] for v in values.columns])
        ax.tick_params(length=0, pad=5, top=True, labeltop=True, labelbottom=False)
        ax.tick_params(axis="x", labelsize=10)
        ax.set_title(label, color=colour, loc="left", size=13, pad=10, weight="bold")
        bar = fig.colorbar(
            mesh,
            cax=fig.add_axes([left, 0.078, 0.383, 0.011]),
            orientation="horizontal",
            ticks=np.linspace(0, upper, 5),
        )
        bar.outline.set_visible(False)
        bar.ax.tick_params(length=0, labelsize=10)
    save(fig, "country_paths")


if __name__ == "__main__":
    ranks = pd.read_csv(ROOT / "country_rankings.csv").sort_values("sbii_t_rank")
    rankings(ranks)
    annual(ranks, pd.read_csv(ROOT / "data_sbii.csv"))
