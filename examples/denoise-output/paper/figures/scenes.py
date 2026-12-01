"""PSNR against the number of training scenes at noise level 25: more scenes do not close the blind-spot deficit."""

import math

import matplotlib.pyplot as plt
import scientistcrew_fig as sf

sf.use()
fig, ax = sf.figure("column", aspect=0.56)

# Scene counts: four from the scene-count experiment, three more from the blind-spot shot-budget runs.
counts = [sf.recipe(k) for k in ("scenes_min", "scenes_second", "scenes_e1", "scenes_max")]
budget_counts = [sf.recipe(f"scenes_n2s_b{b}") for b in (1700, 6800, 13600)]


def scene_series(method):
    """Seed means and sample standard deviations of one method at the four scene counts."""
    return ([sf.recipe(f"psnr_{method}_s25_n{n:.0f}") for n in counts],
            [sf.recipe(f"psnrstd_{method}_s25_n{n:.0f}") for n in counts])


clean_y, clean_sd = scene_series("n2c")
pair_y, pair_sd = scene_series("n2n")
blind_y, blind_sd = scene_series("n2s")
budget_y = [sf.recipe(f"psnr_n2s_b{b}") for b in (1700, 6800, 13600)]
budget_sd = [sf.recipe(f"psnrstd_n2s_b{b}") for b in (1700, 6800, 13600)]

c_clean = sf.color("Clean target", reference=True)
c_pair = sf.color("Noise2Noise", ours=True)
c_blind = sf.color("Blind spot", partner=True)
ink = plt.rcParams["text.color"]

clean_style = dict(color=c_clean, marker="o", markersize=6.0, markerfacecolor="none",
                   markeredgecolor=c_clean, markeredgewidth=1.1)
pair_style = dict(color=c_pair, marker="o", markersize=4.4, markerfacecolor=c_pair,
                  markeredgecolor=c_pair, markeredgewidth=0.8)
blind_style = dict(color=c_blind, marker="s", markersize=3.8, markerfacecolor=c_blind,
                   markeredgecolor=c_blind, markeredgewidth=0.8)
budget_style = dict(color=c_blind, marker="s", markersize=6.4, markerfacecolor="none",
                    markeredgecolor=c_blind, markeredgewidth=0.9)
bars = dict(capsize=1.8, capthick=0.8, elinewidth=0.8)
dashed = (0, (2.4, 1.3))  # short dashes, so that the line still reads as dashed in the short legend handle

# Noise2Noise first; the open clean-target circles sit on top so that both stay visible where the means coincide.
ax.errorbar(counts, pair_y, yerr=pair_sd, linestyle="-", linewidth=1.4, zorder=3, **pair_style, **bars)
ax.errorbar(counts, clean_y, yerr=clean_sd, linestyle=dashed, linewidth=1.1, zorder=4, **clean_style, **bars)

# One blind-spot line through all seven runs in scene order.
joined = sorted(zip(counts + budget_counts, blind_y + budget_y))
ax.plot([x for x, _ in joined], [y for _, y in joined], "-", color=c_blind, linewidth=1.4, zorder=3)
ax.errorbar(counts, blind_y, yerr=blind_sd, linestyle="none", zorder=4, **blind_style, **bars)
ax.errorbar(budget_counts, budget_y, yerr=budget_sd, linestyle="none", zorder=5, **budget_style, **bars)

ax.set_xscale("log")
ax.set_xlim(80, 17000)
ticks = counts + [budget_counts[-1]]
ax.set_xticks(ticks, [f"{t:,.0f}" for t in ticks])
ax.minorticks_off()
ax.set_ylim(27.42, 30.55)
ax.set_yticks([28.0, 28.5, 29.0, 29.5, 30.0, 30.5])
ax.set_xlabel("Training scenes")
ax.set_ylabel("PSNR (dB)")


def on_line(x, ys):
    """Height of a plotted line at scene count x (the lines are straight on the log axis)."""
    for (x0, y0), (x1, y1) in zip(zip(counts, ys), zip(counts[1:], ys[1:])):
        if x0 <= x <= x1:
            t = math.log(x / x0) / math.log(x1 / x0)
            return y0 + t * (y1 - y0)
    raise ValueError(x)


# (1) The deficit: a double-headed arrow between two scene counts, from the blind-spot line to the clean-target line.
x_gap = math.sqrt(counts[1] * counts[2])
ax.annotate("", xy=(x_gap, on_line(x_gap, clean_y)), xytext=(x_gap, on_line(x_gap, blind_y)), zorder=2,
            arrowprops=dict(arrowstyle="<|-|>", color=ink, linewidth=1.1, mutation_scale=9, shrinkA=1.5, shrinkB=1.5))
gap_lo, gap_hi = sf.recipe("gap_n2c_n2s_scenes_min"), sf.recipe("gap_n2c_n2s_scenes_max")
ax.annotate(f"{gap_lo:.1f} to {gap_hi:.1f} dB\nbelow clean", xy=(x_gap, 29.03), xytext=(7, 0),
            textcoords="offset points", ha="left", va="center", fontsize=10, fontweight="bold", linespacing=1.25,
            color=ink)

# (2) Flat blind spot.
span = sf.recipe("range_allscenes_n2s")
ratio = sf.recipe("scene_ratio_n2s_all")
ax.text(math.sqrt(counts[0] * budget_counts[-1]), 27.65, f"spans {span:.2f} dB over {ratio:.0f}× scenes",
        ha="center", va="center", fontsize=7.5, color=ink)

# (3) Noise2Noise loses quality at the smallest scene count.
drop = sf.recipe("diff_scenes100_400_n2n")
assert drop < 0, "the note says 'below', so Noise2Noise at 100 scenes must be lower than at 400"
ax.annotate(f"{-drop:.2f} dB below {counts[1]:.0f}", xy=(counts[0], pair_y[0]), xytext=(86, 29.62),
            ha="left", va="center", fontsize=7.5, color=c_pair,
            arrowprops=dict(arrowstyle="-", color=c_pair, linewidth=0.8, shrinkA=1, shrinkB=4.5,
                            relpos=(0.18, 1.0)))

# Legend entries without error bars.
ax.plot([], [], linestyle=dashed, linewidth=1.1, label="Clean target", **clean_style)
ax.plot([], [], linestyle="-", linewidth=1.4, label="Noise2Noise", **pair_style)
ax.plot([], [], linestyle="-", linewidth=1.4, label="Blind spot", **blind_style)
ax.plot([], [], linestyle="none", label="Budget runs", **budget_style)
# One row, centred on the figure (not the axes) with tight spacing so that four entries fit the column width.
fig.legend(*ax.get_legend_handles_labels(), loc="outside upper center", ncols=4, frameon=False, fontsize=7.5,
           handlelength=1.5, handletextpad=0.25, columnspacing=0.45, borderpad=0.0, borderaxespad=0.1,
           markerscale=0.85)

sf.save(fig, "scenes")
