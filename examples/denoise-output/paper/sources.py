"""Recipes for the numbers in this paper. Each returns the unrounded value printed next to \\src{key}.

`source` and `load(path)` are provided by the checker; do not import or define them. Paths are relative to the
repository root. Read raw results, configs or scripts, never Markdown notes.

Conventions
-----------
Methods as named in results/runs.jsonl: n2c (clean target), n2c_avg4 / n2c_avg16 (target with the noise level of a
4- / 16-shot mean), n2n (Noise2Noise), n2s (single-shot blind spot), nlm, wavelet, noisy (the noisy input).
PSNR (dB) and SSIM of a run are means over the test images. "Seed mean" averages those run values over the training
seeds. Standard deviations are sample standard deviations over training seeds, not over images.

Key patterns
------------
psnr_/psnrstd_/ssim_/ssimstd_{method}_s{sigma}_n{scenes}   noise-level and scene-count settings
psnr_/psnrstd_/ssim_{method}_b{shots}                      shot-budget settings (all at sigma 25)
diff_*, diffssim_*, diffstd_*                              first method minus second method, in the order of the key
gap_*                                                      reference or two-shot method minus blind spot

Per-seed values for paired tests (seed order 0, 1, 2)
-----------------------------------------------------
_psnrs(method, sigma, scenes), _ssims(method, sigma, scenes)      one value per seed (nlm/wavelet/noisy: one, scenes=0)
_psnrs_budget(method, shots), _ssims_budget(method, shots)        one value per seed, sigma 25, by shot budget
"""

_CLASSICAL = ("noisy", "nlm", "wavelet")
_MULTI = ("n2c_avg16", "n2c_avg4", "n2n")  # shot-budget strategies with at least two shots per scene


# ---------------------------------------------------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------------------------------------------------

def _cfg():
    return load("experiments/config.json")


def _all_runs():
    return load("results/runs.jsonl")


def _in_seed_order(rows, method, what):
    rows = sorted(rows, key=lambda r: r["seed"])
    want = [0] if method in _CLASSICAL else _cfg()["seeds"]
    got = [r["seed"] for r in rows]
    assert got == want, f"{method} {what}: seeds {got}, expected {want}"
    return rows


def _runs(method, sigma, scenes):
    """Run records of one setting in seed order (scenes=0 for nlm, wavelet, noisy)."""
    rows = [r for r in _all_runs() if r["method"] == method and r["sigma"] == sigma and r["scenes"] == scenes]
    return _in_seed_order(rows, method, f"sigma={sigma} scenes={scenes}")


def _runs_budget(method, shots):
    """Run records of one learned method at one camera-shot budget (shot-budget sigma) in seed order."""
    sigma = _cfg()["e3_shots"]["sigma"]
    rows = [r for r in _all_runs() if r["method"] == method and r["sigma"] == sigma and r["shots"] == shots]
    return _in_seed_order(rows, method, f"shots={shots}")


def _psnrs(method, sigma, scenes):
    return [r["psnr"] for r in _runs(method, sigma, scenes)]


def _ssims(method, sigma, scenes):
    return [r["ssim"] for r in _runs(method, sigma, scenes)]


def _psnrs_budget(method, shots):
    return [r["psnr"] for r in _runs_budget(method, shots)]


def _ssims_budget(method, shots):
    return [r["ssim"] for r in _runs_budget(method, shots)]


def _mean(xs):
    return sum(xs) / len(xs)


def _std(xs):
    import statistics
    return statistics.stdev(xs)


def _psnr(method, sigma, scenes=1600):
    return _mean(_psnrs(method, sigma, 0 if method in _CLASSICAL else scenes))


def _ssim(method, sigma, scenes=1600):
    return _mean(_ssims(method, sigma, 0 if method in _CLASSICAL else scenes))


def _psnr_b(method, shots):
    return _mean(_psnrs_budget(method, shots))


def _diff(a, b, sigma, scenes=1600):
    return _psnr(a, sigma, scenes) - _psnr(b, sigma, scenes)


def _diffssim(a, b, sigma, scenes=1600):
    return _ssim(a, sigma, scenes) - _ssim(b, sigma, scenes)


def _paired(a, b, sigma, scenes=1600):
    """Per-seed PSNR differences a - b at one setting (both learned), seed order."""
    return [x - y for x, y in zip(_psnrs(a, sigma, scenes), _psnrs(b, sigma, scenes))]


def _scene_means(method):
    e2 = _cfg()["e2_scenes"]
    return [_psnr(method, e2["sigma"], n) for n in e2["scenes"]]


def _multi_means(budgets=None):
    budgets = budgets or _cfg()["e3_shots"]["shots"]
    return [_psnr_b(m, b) for b in budgets for m in _MULTI]


def _classical_margins():
    """PSNR of n2c and of n2n minus the better of nlm and wavelet, at each noise level (1600 scenes)."""
    out = []
    for s in _cfg()["e1_noise"]["sigmas"]:
        best = max(_psnr("nlm", s), _psnr("wavelet", s))
        out += [_psnr("n2c", s) - best, _psnr("n2n", s) - best]
    return out


def _blind_budget_gaps():
    """For each budget and each strategy with >= 2 shots per scene: its PSNR minus the blind spot's at that budget."""
    return [_psnr_b(m, b) - _psnr_b("n2s", b) for b in _cfg()["e3_shots"]["shots"] for m in _MULTI]


def _learned_settings():
    """Per-seed PSNR lists of every learned setting."""
    groups = {}
    for r in _all_runs():
        if r["method"] not in _CLASSICAL:
            groups.setdefault((r["method"], r["sigma"], r["scenes"]), []).append(r)
    return [[r["psnr"] for r in _in_seed_order(v, k[0], str(k))] for k, v in groups.items()]


def _only(values):
    vs = set(values)
    assert len(vs) == 1, f"expected one value, found {sorted(vs)}"
    return vs.pop()


def _code(path, pattern):
    """The single regex match of `pattern` in a script (all occurrences must agree)."""
    import re
    found = re.findall(pattern, load(path))
    assert found, f"{pattern!r} not found in {path}"
    return _only(found)


def _shots_per_scene(method):
    return _only(r["shots"] / r["scenes"] for r in _all_runs() if r["method"] == method)


def _scenes_at_budget(method, shots):
    return _only(r["scenes"] for r in _runs_budget(method, shots))


def _avg_ks():
    return [int(m[len("n2c_avg"):]) for m in _cfg()["e3_shots"]["strategies"] if m.startswith("n2c_avg")]


def _case(percentile):
    cases = [c for c in load("results/qual/cases.json")["cases"] if c["percentile"] == percentile]
    assert len(cases) == 1, f"expected one qualitative case at percentile {percentile}, found {len(cases)}"
    return cases[0]


# =====================================================================================================================
# 1. Noise levels, 1600 training scenes: PSNR seed means
# =====================================================================================================================

@source("psnr_n2c_s15_n1600", means="PSNR (dB), clean-target training, sigma 15, 1600 scenes, 200 test images, mean over 3 seeds")
def psnr_n2c_s15_n1600():
    return _psnr("n2c", 15)


@source("psnr_n2c_s25_n1600", means="PSNR (dB), clean-target training, sigma 25, 1600 scenes, 200 test images, mean over 3 seeds")
def psnr_n2c_s25_n1600():
    return _psnr("n2c", 25)


@source("psnr_n2c_s50_n1600", means="PSNR (dB), clean-target training, sigma 50, 1600 scenes, 200 test images, mean over 3 seeds")
def psnr_n2c_s50_n1600():
    return _psnr("n2c", 50)


@source("psnr_n2n_s15_n1600", means="PSNR (dB), Noise2Noise, sigma 15, 1600 scenes, 200 test images, mean over 3 seeds")
def psnr_n2n_s15_n1600():
    return _psnr("n2n", 15)


@source("psnr_n2n_s25_n1600", means="PSNR (dB), Noise2Noise, sigma 25, 1600 scenes, 200 test images, mean over 3 seeds")
def psnr_n2n_s25_n1600():
    return _psnr("n2n", 25)


@source("psnr_n2n_s50_n1600", means="PSNR (dB), Noise2Noise, sigma 50, 1600 scenes, 200 test images, mean over 3 seeds")
def psnr_n2n_s50_n1600():
    return _psnr("n2n", 50)


@source("psnr_n2s_s15_n1600", means="PSNR (dB), single-shot blind spot, sigma 15, 1600 scenes, 200 test images, mean over 3 seeds")
def psnr_n2s_s15_n1600():
    return _psnr("n2s", 15)


@source("psnr_n2s_s25_n1600", means="PSNR (dB), single-shot blind spot, sigma 25, 1600 scenes, 200 test images, mean over 3 seeds")
def psnr_n2s_s25_n1600():
    return _psnr("n2s", 25)


@source("psnr_n2s_s50_n1600", means="PSNR (dB), single-shot blind spot, sigma 50, 1600 scenes, 200 test images, mean over 3 seeds")
def psnr_n2s_s50_n1600():
    return _psnr("n2s", 50)


@source("psnr_nlm_s15", means="PSNR (dB), non-local means given true sigma, sigma 15, 200 test images, one run (no training)")
def psnr_nlm_s15():
    return _psnr("nlm", 15)


@source("psnr_nlm_s25", means="PSNR (dB), non-local means given true sigma, sigma 25, 200 test images, one run (no training)")
def psnr_nlm_s25():
    return _psnr("nlm", 25)


@source("psnr_nlm_s50", means="PSNR (dB), non-local means given true sigma, sigma 50, 200 test images, one run (no training)")
def psnr_nlm_s50():
    return _psnr("nlm", 50)


@source("psnr_wavelet_s15", means="PSNR (dB), BayesShrink wavelet shrinkage given true sigma, sigma 15, 200 test images, one run")
def psnr_wavelet_s15():
    return _psnr("wavelet", 15)


@source("psnr_wavelet_s25", means="PSNR (dB), BayesShrink wavelet shrinkage given true sigma, sigma 25, 200 test images, one run")
def psnr_wavelet_s25():
    return _psnr("wavelet", 25)


@source("psnr_wavelet_s50", means="PSNR (dB), BayesShrink wavelet shrinkage given true sigma, sigma 50, 200 test images, one run")
def psnr_wavelet_s50():
    return _psnr("wavelet", 50)


@source("psnr_noisy_s15", means="PSNR (dB) of the noisy input clipped to [0,1], sigma 15, 200 test images, one run")
def psnr_noisy_s15():
    return _psnr("noisy", 15)


@source("psnr_noisy_s25", means="PSNR (dB) of the noisy input clipped to [0,1], sigma 25, 200 test images, one run")
def psnr_noisy_s25():
    return _psnr("noisy", 25)


@source("psnr_noisy_s50", means="PSNR (dB) of the noisy input clipped to [0,1], sigma 50, 200 test images, one run")
def psnr_noisy_s50():
    return _psnr("noisy", 50)


# PSNR standard deviation over seeds, noise levels ---------------------------------------------------------------------

@source("psnrstd_n2c_s15_n1600", means="sample std over 3 seeds of test PSNR (dB), clean target, sigma 15, 1600 scenes")
def psnrstd_n2c_s15_n1600():
    return _std(_psnrs("n2c", 15, 1600))


@source("psnrstd_n2c_s25_n1600", means="sample std over 3 seeds of test PSNR (dB), clean target, sigma 25, 1600 scenes")
def psnrstd_n2c_s25_n1600():
    return _std(_psnrs("n2c", 25, 1600))


@source("psnrstd_n2c_s50_n1600", means="sample std over 3 seeds of test PSNR (dB), clean target, sigma 50, 1600 scenes")
def psnrstd_n2c_s50_n1600():
    return _std(_psnrs("n2c", 50, 1600))


@source("psnrstd_n2n_s15_n1600", means="sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 15, 1600 scenes")
def psnrstd_n2n_s15_n1600():
    return _std(_psnrs("n2n", 15, 1600))


@source("psnrstd_n2n_s25_n1600", means="sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 25, 1600 scenes")
def psnrstd_n2n_s25_n1600():
    return _std(_psnrs("n2n", 25, 1600))


@source("psnrstd_n2n_s50_n1600", means="sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 50, 1600 scenes")
def psnrstd_n2n_s50_n1600():
    return _std(_psnrs("n2n", 50, 1600))


@source("psnrstd_n2s_s15_n1600", means="sample std over 3 seeds of test PSNR (dB), blind spot, sigma 15, 1600 scenes")
def psnrstd_n2s_s15_n1600():
    return _std(_psnrs("n2s", 15, 1600))


@source("psnrstd_n2s_s25_n1600", means="sample std over 3 seeds of test PSNR (dB), blind spot, sigma 25, 1600 scenes")
def psnrstd_n2s_s25_n1600():
    return _std(_psnrs("n2s", 25, 1600))


@source("psnrstd_n2s_s50_n1600", means="sample std over 3 seeds of test PSNR (dB), blind spot, sigma 50, 1600 scenes")
def psnrstd_n2s_s50_n1600():
    return _std(_psnrs("n2s", 50, 1600))


# SSIM, noise levels ---------------------------------------------------------------------------------------------------

@source("ssim_n2c_s15_n1600", means="SSIM (0-1), clean-target training, sigma 15, 1600 scenes, 200 test images, mean over 3 seeds")
def ssim_n2c_s15_n1600():
    return _ssim("n2c", 15)


@source("ssim_n2c_s25_n1600", means="SSIM (0-1), clean-target training, sigma 25, 1600 scenes, 200 test images, mean over 3 seeds")
def ssim_n2c_s25_n1600():
    return _ssim("n2c", 25)


@source("ssim_n2c_s50_n1600", means="SSIM (0-1), clean-target training, sigma 50, 1600 scenes, 200 test images, mean over 3 seeds")
def ssim_n2c_s50_n1600():
    return _ssim("n2c", 50)


@source("ssim_n2n_s15_n1600", means="SSIM (0-1), Noise2Noise, sigma 15, 1600 scenes, 200 test images, mean over 3 seeds")
def ssim_n2n_s15_n1600():
    return _ssim("n2n", 15)


@source("ssim_n2n_s25_n1600", means="SSIM (0-1), Noise2Noise, sigma 25, 1600 scenes, 200 test images, mean over 3 seeds")
def ssim_n2n_s25_n1600():
    return _ssim("n2n", 25)


@source("ssim_n2n_s50_n1600", means="SSIM (0-1), Noise2Noise, sigma 50, 1600 scenes, 200 test images, mean over 3 seeds")
def ssim_n2n_s50_n1600():
    return _ssim("n2n", 50)


@source("ssim_n2s_s15_n1600", means="SSIM (0-1), single-shot blind spot, sigma 15, 1600 scenes, 200 test images, mean over 3 seeds")
def ssim_n2s_s15_n1600():
    return _ssim("n2s", 15)


@source("ssim_n2s_s25_n1600", means="SSIM (0-1), single-shot blind spot, sigma 25, 1600 scenes, 200 test images, mean over 3 seeds")
def ssim_n2s_s25_n1600():
    return _ssim("n2s", 25)


@source("ssim_n2s_s50_n1600", means="SSIM (0-1), single-shot blind spot, sigma 50, 1600 scenes, 200 test images, mean over 3 seeds")
def ssim_n2s_s50_n1600():
    return _ssim("n2s", 50)


@source("ssim_nlm_s15", means="SSIM (0-1), non-local means given true sigma, sigma 15, 200 test images, one run")
def ssim_nlm_s15():
    return _ssim("nlm", 15)


@source("ssim_nlm_s25", means="SSIM (0-1), non-local means given true sigma, sigma 25, 200 test images, one run")
def ssim_nlm_s25():
    return _ssim("nlm", 25)


@source("ssim_nlm_s50", means="SSIM (0-1), non-local means given true sigma, sigma 50, 200 test images, one run")
def ssim_nlm_s50():
    return _ssim("nlm", 50)


@source("ssim_wavelet_s15", means="SSIM (0-1), BayesShrink wavelet shrinkage given true sigma, sigma 15, 200 test images, one run")
def ssim_wavelet_s15():
    return _ssim("wavelet", 15)


@source("ssim_wavelet_s25", means="SSIM (0-1), BayesShrink wavelet shrinkage given true sigma, sigma 25, 200 test images, one run")
def ssim_wavelet_s25():
    return _ssim("wavelet", 25)


@source("ssim_wavelet_s50", means="SSIM (0-1), BayesShrink wavelet shrinkage given true sigma, sigma 50, 200 test images, one run")
def ssim_wavelet_s50():
    return _ssim("wavelet", 50)


@source("ssim_noisy_s15", means="SSIM (0-1) of the noisy input clipped to [0,1], sigma 15, 200 test images, one run")
def ssim_noisy_s15():
    return _ssim("noisy", 15)


@source("ssim_noisy_s25", means="SSIM (0-1) of the noisy input clipped to [0,1], sigma 25, 200 test images, one run")
def ssim_noisy_s25():
    return _ssim("noisy", 25)


@source("ssim_noisy_s50", means="SSIM (0-1) of the noisy input clipped to [0,1], sigma 50, 200 test images, one run")
def ssim_noisy_s50():
    return _ssim("noisy", 50)


@source("ssimstd_n2c_s15_n1600", means="sample std over 3 seeds of test SSIM, clean target, sigma 15, 1600 scenes")
def ssimstd_n2c_s15_n1600():
    return _std(_ssims("n2c", 15, 1600))


@source("ssimstd_n2c_s25_n1600", means="sample std over 3 seeds of test SSIM, clean target, sigma 25, 1600 scenes")
def ssimstd_n2c_s25_n1600():
    return _std(_ssims("n2c", 25, 1600))


@source("ssimstd_n2c_s50_n1600", means="sample std over 3 seeds of test SSIM, clean target, sigma 50, 1600 scenes")
def ssimstd_n2c_s50_n1600():
    return _std(_ssims("n2c", 50, 1600))


@source("ssimstd_n2n_s15_n1600", means="sample std over 3 seeds of test SSIM, Noise2Noise, sigma 15, 1600 scenes")
def ssimstd_n2n_s15_n1600():
    return _std(_ssims("n2n", 15, 1600))


@source("ssimstd_n2n_s25_n1600", means="sample std over 3 seeds of test SSIM, Noise2Noise, sigma 25, 1600 scenes")
def ssimstd_n2n_s25_n1600():
    return _std(_ssims("n2n", 25, 1600))


@source("ssimstd_n2n_s50_n1600", means="sample std over 3 seeds of test SSIM, Noise2Noise, sigma 50, 1600 scenes")
def ssimstd_n2n_s50_n1600():
    return _std(_ssims("n2n", 50, 1600))


@source("ssimstd_n2s_s15_n1600", means="sample std over 3 seeds of test SSIM, blind spot, sigma 15, 1600 scenes")
def ssimstd_n2s_s15_n1600():
    return _std(_ssims("n2s", 15, 1600))


@source("ssimstd_n2s_s25_n1600", means="sample std over 3 seeds of test SSIM, blind spot, sigma 25, 1600 scenes")
def ssimstd_n2s_s25_n1600():
    return _std(_ssims("n2s", 25, 1600))


@source("ssimstd_n2s_s50_n1600", means="sample std over 3 seeds of test SSIM, blind spot, sigma 50, 1600 scenes")
def ssimstd_n2s_s50_n1600():
    return _std(_ssims("n2s", 50, 1600))


# Differences at 1600 scenes -------------------------------------------------------------------------------------------

@source("diff_n2n_n2c_s15", means="PSNR (dB) Noise2Noise minus clean target, sigma 15, 1600 scenes, difference of 3-seed means")
def diff_n2n_n2c_s15():
    return _diff("n2n", "n2c", 15)


@source("diff_n2n_n2c_s25", means="PSNR (dB) Noise2Noise minus clean target, sigma 25, 1600 scenes, difference of 3-seed means")
def diff_n2n_n2c_s25():
    return _diff("n2n", "n2c", 25)


@source("diff_n2n_n2c_s50", means="PSNR (dB) Noise2Noise minus clean target, sigma 50, 1600 scenes, difference of 3-seed means")
def diff_n2n_n2c_s50():
    return _diff("n2n", "n2c", 50)


@source("diffstd_n2n_n2c_s15", means="sample std over 3 seeds of the same-seed PSNR difference (dB) n2n minus n2c, sigma 15, 1600 scenes")
def diffstd_n2n_n2c_s15():
    return _std(_paired("n2n", "n2c", 15))


@source("diffstd_n2n_n2c_s25", means="sample std over 3 seeds of the same-seed PSNR difference (dB) n2n minus n2c, sigma 25, 1600 scenes")
def diffstd_n2n_n2c_s25():
    return _std(_paired("n2n", "n2c", 25))


@source("diffstd_n2n_n2c_s50", means="sample std over 3 seeds of the same-seed PSNR difference (dB) n2n minus n2c, sigma 50, 1600 scenes")
def diffstd_n2n_n2c_s50():
    return _std(_paired("n2n", "n2c", 50))


@source("maxabsdiff_n2n_n2c_n1600", means="largest absolute difference (dB) of 3-seed mean PSNR between n2n and n2c over sigma 15, 25, 50, 1600 scenes")
def maxabsdiff_n2n_n2c_n1600():
    return max(abs(_diff("n2n", "n2c", s)) for s in _cfg()["e1_noise"]["sigmas"])


@source("diffssim_n2n_n2c_s15", means="SSIM Noise2Noise minus clean target, sigma 15, 1600 scenes, difference of 3-seed means")
def diffssim_n2n_n2c_s15():
    return _diffssim("n2n", "n2c", 15)


@source("diffssim_n2n_n2c_s25", means="SSIM Noise2Noise minus clean target, sigma 25, 1600 scenes, difference of 3-seed means")
def diffssim_n2n_n2c_s25():
    return _diffssim("n2n", "n2c", 25)


@source("diffssim_n2n_n2c_s50", means="SSIM Noise2Noise minus clean target, sigma 50, 1600 scenes, difference of 3-seed means")
def diffssim_n2n_n2c_s50():
    return _diffssim("n2n", "n2c", 50)


@source("diff_n2n_nlm_s15", means="PSNR (dB) Noise2Noise (1600 scenes, 3-seed mean) minus non-local means, sigma 15")
def diff_n2n_nlm_s15():
    return _diff("n2n", "nlm", 15)


@source("diff_n2n_nlm_s25", means="PSNR (dB) Noise2Noise (1600 scenes, 3-seed mean) minus non-local means, sigma 25")
def diff_n2n_nlm_s25():
    return _diff("n2n", "nlm", 25)


@source("diff_n2n_nlm_s50", means="PSNR (dB) Noise2Noise (1600 scenes, 3-seed mean) minus non-local means, sigma 50")
def diff_n2n_nlm_s50():
    return _diff("n2n", "nlm", 50)


@source("diff_n2c_nlm_s15", means="PSNR (dB) clean target (1600 scenes, 3-seed mean) minus non-local means, sigma 15")
def diff_n2c_nlm_s15():
    return _diff("n2c", "nlm", 15)


@source("diff_n2c_nlm_s25", means="PSNR (dB) clean target (1600 scenes, 3-seed mean) minus non-local means, sigma 25")
def diff_n2c_nlm_s25():
    return _diff("n2c", "nlm", 25)


@source("diff_n2c_nlm_s50", means="PSNR (dB) clean target (1600 scenes, 3-seed mean) minus non-local means, sigma 50")
def diff_n2c_nlm_s50():
    return _diff("n2c", "nlm", 50)


@source("margin_pair_classical_min", means="smallest PSNR margin (dB) of n2c or n2n (1600 scenes, 3-seed mean) over the better of NLM and wavelet, over sigma 15, 25, 50")
def margin_pair_classical_min():
    return min(_classical_margins())


@source("margin_pair_classical_max", means="largest PSNR margin (dB) of n2c or n2n (1600 scenes, 3-seed mean) over the better of NLM and wavelet, over sigma 15, 25, 50")
def margin_pair_classical_max():
    return max(_classical_margins())


@source("diff_n2s_nlm_s15", means="PSNR (dB) blind spot (1600 scenes, 3-seed mean) minus non-local means, sigma 15; negative = blind spot worse")
def diff_n2s_nlm_s15():
    return _diff("n2s", "nlm", 15)


@source("diff_n2s_nlm_s25", means="PSNR (dB) blind spot (1600 scenes, 3-seed mean) minus non-local means, sigma 25; negative = blind spot worse")
def diff_n2s_nlm_s25():
    return _diff("n2s", "nlm", 25)


@source("diff_n2s_nlm_s50", means="PSNR (dB) blind spot (1600 scenes, 3-seed mean) minus non-local means, sigma 50; negative = blind spot worse")
def diff_n2s_nlm_s50():
    return _diff("n2s", "nlm", 50)


@source("diff_n2s_wavelet_s15", means="PSNR (dB) blind spot (1600 scenes, 3-seed mean) minus wavelet shrinkage, sigma 15; negative = blind spot worse")
def diff_n2s_wavelet_s15():
    return _diff("n2s", "wavelet", 15)


@source("diff_n2s_wavelet_s25", means="PSNR (dB) blind spot (1600 scenes, 3-seed mean) minus wavelet shrinkage, sigma 25; negative = blind spot worse")
def diff_n2s_wavelet_s25():
    return _diff("n2s", "wavelet", 25)


@source("diff_n2s_wavelet_s50", means="PSNR (dB) blind spot (1600 scenes, 3-seed mean) minus wavelet shrinkage, sigma 50; negative = blind spot worse")
def diff_n2s_wavelet_s50():
    return _diff("n2s", "wavelet", 50)


@source("diffssim_n2s_nlm_s15", means="SSIM blind spot (1600 scenes, 3-seed mean) minus non-local means, sigma 15; negative = blind spot worse")
def diffssim_n2s_nlm_s15():
    return _diffssim("n2s", "nlm", 15)


@source("diffssim_n2s_nlm_s25", means="SSIM blind spot (1600 scenes, 3-seed mean) minus non-local means, sigma 25; negative = blind spot worse")
def diffssim_n2s_nlm_s25():
    return _diffssim("n2s", "nlm", 25)


@source("diffssim_n2s_nlm_s50", means="SSIM blind spot (1600 scenes, 3-seed mean) minus non-local means, sigma 50; negative = blind spot worse")
def diffssim_n2s_nlm_s50():
    return _diffssim("n2s", "nlm", 50)


@source("gap_n2c_n2s_s15", means="blind-spot gap: PSNR (dB) clean target minus blind spot, sigma 15, 1600 scenes, 3-seed means")
def gap_n2c_n2s_s15():
    return _diff("n2c", "n2s", 15)


@source("gap_n2c_n2s_s25", means="blind-spot gap: PSNR (dB) clean target minus blind spot, sigma 25, 1600 scenes, 3-seed means")
def gap_n2c_n2s_s25():
    return _diff("n2c", "n2s", 25)


@source("gap_n2c_n2s_s50", means="blind-spot gap: PSNR (dB) clean target minus blind spot, sigma 50, 1600 scenes, 3-seed means")
def gap_n2c_n2s_s50():
    return _diff("n2c", "n2s", 50)


@source("gap_n2n_n2s_s15", means="blind-spot gap: PSNR (dB) Noise2Noise minus blind spot, sigma 15, 1600 scenes, 3-seed means")
def gap_n2n_n2s_s15():
    return _diff("n2n", "n2s", 15)


@source("gap_n2n_n2s_s25", means="blind-spot gap: PSNR (dB) Noise2Noise minus blind spot, sigma 25, 1600 scenes, 3-seed means")
def gap_n2n_n2s_s25():
    return _diff("n2n", "n2s", 25)


@source("gap_n2n_n2s_s50", means="blind-spot gap: PSNR (dB) Noise2Noise minus blind spot, sigma 50, 1600 scenes, 3-seed means")
def gap_n2n_n2s_s50():
    return _diff("n2n", "n2s", 50)


@source("gapssim_n2c_n2s_s15", means="blind-spot gap in SSIM: clean target minus blind spot, sigma 15, 1600 scenes, 3-seed means")
def gapssim_n2c_n2s_s15():
    return _diffssim("n2c", "n2s", 15)


@source("gapssim_n2c_n2s_s25", means="blind-spot gap in SSIM: clean target minus blind spot, sigma 25, 1600 scenes, 3-seed means")
def gapssim_n2c_n2s_s25():
    return _diffssim("n2c", "n2s", 25)


@source("gapssim_n2c_n2s_s50", means="blind-spot gap in SSIM: clean target minus blind spot, sigma 50, 1600 scenes, 3-seed means")
def gapssim_n2c_n2s_s50():
    return _diffssim("n2c", "n2s", 50)


# =====================================================================================================================
# 2. Scene counts at sigma 25 (1600 scenes is in section 1)
# =====================================================================================================================

@source("psnr_n2c_s25_n100", means="PSNR (dB), clean target, sigma 25, 100 scenes, mean over 3 seeds")
def psnr_n2c_s25_n100():
    return _psnr("n2c", 25, 100)


@source("psnr_n2c_s25_n400", means="PSNR (dB), clean target, sigma 25, 400 scenes, mean over 3 seeds")
def psnr_n2c_s25_n400():
    return _psnr("n2c", 25, 400)


@source("psnr_n2c_s25_n6400", means="PSNR (dB), clean target, sigma 25, 6400 scenes, mean over 3 seeds")
def psnr_n2c_s25_n6400():
    return _psnr("n2c", 25, 6400)


@source("psnr_n2n_s25_n100", means="PSNR (dB), Noise2Noise, sigma 25, 100 scenes, mean over 3 seeds")
def psnr_n2n_s25_n100():
    return _psnr("n2n", 25, 100)


@source("psnr_n2n_s25_n400", means="PSNR (dB), Noise2Noise, sigma 25, 400 scenes, mean over 3 seeds")
def psnr_n2n_s25_n400():
    return _psnr("n2n", 25, 400)


@source("psnr_n2n_s25_n6400", means="PSNR (dB), Noise2Noise, sigma 25, 6400 scenes, mean over 3 seeds")
def psnr_n2n_s25_n6400():
    return _psnr("n2n", 25, 6400)


@source("psnr_n2s_s25_n100", means="PSNR (dB), blind spot, sigma 25, 100 scenes, mean over 3 seeds")
def psnr_n2s_s25_n100():
    return _psnr("n2s", 25, 100)


@source("psnr_n2s_s25_n400", means="PSNR (dB), blind spot, sigma 25, 400 scenes, mean over 3 seeds")
def psnr_n2s_s25_n400():
    return _psnr("n2s", 25, 400)


@source("psnr_n2s_s25_n6400", means="PSNR (dB), blind spot, sigma 25, 6400 scenes, mean over 3 seeds")
def psnr_n2s_s25_n6400():
    return _psnr("n2s", 25, 6400)


@source("psnrstd_n2c_s25_n100", means="sample std over 3 seeds of test PSNR (dB), clean target, sigma 25, 100 scenes")
def psnrstd_n2c_s25_n100():
    return _std(_psnrs("n2c", 25, 100))


@source("psnrstd_n2c_s25_n400", means="sample std over 3 seeds of test PSNR (dB), clean target, sigma 25, 400 scenes")
def psnrstd_n2c_s25_n400():
    return _std(_psnrs("n2c", 25, 400))


@source("psnrstd_n2c_s25_n6400", means="sample std over 3 seeds of test PSNR (dB), clean target, sigma 25, 6400 scenes")
def psnrstd_n2c_s25_n6400():
    return _std(_psnrs("n2c", 25, 6400))


@source("psnrstd_n2n_s25_n100", means="sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 25, 100 scenes")
def psnrstd_n2n_s25_n100():
    return _std(_psnrs("n2n", 25, 100))


@source("psnrstd_n2n_s25_n400", means="sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 25, 400 scenes")
def psnrstd_n2n_s25_n400():
    return _std(_psnrs("n2n", 25, 400))


@source("psnrstd_n2n_s25_n6400", means="sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 25, 6400 scenes")
def psnrstd_n2n_s25_n6400():
    return _std(_psnrs("n2n", 25, 6400))


@source("psnrstd_n2s_s25_n100", means="sample std over 3 seeds of test PSNR (dB), blind spot, sigma 25, 100 scenes")
def psnrstd_n2s_s25_n100():
    return _std(_psnrs("n2s", 25, 100))


@source("psnrstd_n2s_s25_n400", means="sample std over 3 seeds of test PSNR (dB), blind spot, sigma 25, 400 scenes")
def psnrstd_n2s_s25_n400():
    return _std(_psnrs("n2s", 25, 400))


@source("psnrstd_n2s_s25_n6400", means="sample std over 3 seeds of test PSNR (dB), blind spot, sigma 25, 6400 scenes")
def psnrstd_n2s_s25_n6400():
    return _std(_psnrs("n2s", 25, 6400))


@source("ssim_n2c_s25_n100", means="SSIM, clean target, sigma 25, 100 scenes, mean over 3 seeds")
def ssim_n2c_s25_n100():
    return _ssim("n2c", 25, 100)


@source("ssim_n2c_s25_n400", means="SSIM, clean target, sigma 25, 400 scenes, mean over 3 seeds")
def ssim_n2c_s25_n400():
    return _ssim("n2c", 25, 400)


@source("ssim_n2c_s25_n6400", means="SSIM, clean target, sigma 25, 6400 scenes, mean over 3 seeds")
def ssim_n2c_s25_n6400():
    return _ssim("n2c", 25, 6400)


@source("ssim_n2n_s25_n100", means="SSIM, Noise2Noise, sigma 25, 100 scenes, mean over 3 seeds")
def ssim_n2n_s25_n100():
    return _ssim("n2n", 25, 100)


@source("ssim_n2n_s25_n400", means="SSIM, Noise2Noise, sigma 25, 400 scenes, mean over 3 seeds")
def ssim_n2n_s25_n400():
    return _ssim("n2n", 25, 400)


@source("ssim_n2n_s25_n6400", means="SSIM, Noise2Noise, sigma 25, 6400 scenes, mean over 3 seeds")
def ssim_n2n_s25_n6400():
    return _ssim("n2n", 25, 6400)


@source("ssim_n2s_s25_n100", means="SSIM, blind spot, sigma 25, 100 scenes, mean over 3 seeds")
def ssim_n2s_s25_n100():
    return _ssim("n2s", 25, 100)


@source("ssim_n2s_s25_n400", means="SSIM, blind spot, sigma 25, 400 scenes, mean over 3 seeds")
def ssim_n2s_s25_n400():
    return _ssim("n2s", 25, 400)


@source("ssim_n2s_s25_n6400", means="SSIM, blind spot, sigma 25, 6400 scenes, mean over 3 seeds")
def ssim_n2s_s25_n6400():
    return _ssim("n2s", 25, 6400)


# Effect of the scene count --------------------------------------------------------------------------------------------

@source("range_scenes_n2c", means="clean target, sigma 25: max minus min of the 3-seed mean PSNR (dB) over 100, 400, 1600, 6400 scenes")
def range_scenes_n2c():
    return max(_scene_means("n2c")) - min(_scene_means("n2c"))


@source("range_scenes_n2n", means="Noise2Noise, sigma 25: max minus min of the 3-seed mean PSNR (dB) over 100, 400, 1600, 6400 scenes")
def range_scenes_n2n():
    return max(_scene_means("n2n")) - min(_scene_means("n2n"))


@source("range_scenes_n2s", means="blind spot, sigma 25: max minus min of the 3-seed mean PSNR (dB) over 100, 400, 1600, 6400 scenes")
def range_scenes_n2s():
    return max(_scene_means("n2s")) - min(_scene_means("n2s"))


@source("range_scenes_max", means="largest over n2c, n2n, n2s of the max-minus-min 3-seed mean PSNR (dB) across 100 to 6400 scenes, sigma 25")
def range_scenes_max():
    return max(max(_scene_means(m)) - min(_scene_means(m)) for m in _cfg()["methods"])


@source("diff_scenes100_6400_n2c", means="clean target, sigma 25: PSNR (dB) at 100 scenes minus at 6400 scenes, 3-seed means")
def diff_scenes100_6400_n2c():
    return _psnr("n2c", 25, 100) - _psnr("n2c", 25, 6400)


@source("diff_scenes100_6400_n2n", means="Noise2Noise, sigma 25: PSNR (dB) at 100 scenes minus at 6400 scenes, 3-seed means")
def diff_scenes100_6400_n2n():
    return _psnr("n2n", 25, 100) - _psnr("n2n", 25, 6400)


@source("diff_scenes100_6400_n2s", means="blind spot, sigma 25: PSNR (dB) at 100 scenes minus at 6400 scenes, 3-seed means")
def diff_scenes100_6400_n2s():
    return _psnr("n2s", 25, 100) - _psnr("n2s", 25, 6400)


@source("diff_scenes100_400_n2n", means="Noise2Noise, sigma 25: PSNR (dB) at 100 scenes minus at 400 scenes, 3-seed means")
def diff_scenes100_400_n2n():
    return _psnr("n2n", 25, 100) - _psnr("n2n", 25, 400)


@source("diffssim_scenes100_6400_n2n", means="Noise2Noise, sigma 25: SSIM at 100 scenes minus at 6400 scenes, 3-seed means")
def diffssim_scenes100_6400_n2n():
    return _ssim("n2n", 25, 100) - _ssim("n2n", 25, 6400)


@source("diff_n2n_n2c_s25_n100", means="PSNR (dB) Noise2Noise minus clean target, sigma 25, 100 scenes, difference of 3-seed means")
def diff_n2n_n2c_s25_n100():
    return _diff("n2n", "n2c", 25, 100)


@source("diff_n2n_n2c_s25_n400", means="PSNR (dB) Noise2Noise minus clean target, sigma 25, 400 scenes, difference of 3-seed means")
def diff_n2n_n2c_s25_n400():
    return _diff("n2n", "n2c", 25, 400)


@source("diff_n2n_n2c_s25_n6400", means="PSNR (dB) Noise2Noise minus clean target, sigma 25, 6400 scenes, difference of 3-seed means")
def diff_n2n_n2c_s25_n6400():
    return _diff("n2n", "n2c", 25, 6400)


@source("gap_n2c_n2s_s25_n100", means="blind-spot gap: PSNR (dB) clean target minus blind spot, sigma 25, 100 scenes, 3-seed means")
def gap_n2c_n2s_s25_n100():
    return _diff("n2c", "n2s", 25, 100)


@source("gap_n2c_n2s_s25_n400", means="blind-spot gap: PSNR (dB) clean target minus blind spot, sigma 25, 400 scenes, 3-seed means")
def gap_n2c_n2s_s25_n400():
    return _diff("n2c", "n2s", 25, 400)


@source("gap_n2c_n2s_s25_n6400", means="blind-spot gap: PSNR (dB) clean target minus blind spot, sigma 25, 6400 scenes, 3-seed means")
def gap_n2c_n2s_s25_n6400():
    return _diff("n2c", "n2s", 25, 6400)


@source("gap_n2n_n2s_s25_n100", means="blind-spot gap: PSNR (dB) Noise2Noise minus blind spot, sigma 25, 100 scenes, 3-seed means")
def gap_n2n_n2s_s25_n100():
    return _diff("n2n", "n2s", 25, 100)


@source("gap_n2n_n2s_s25_n400", means="blind-spot gap: PSNR (dB) Noise2Noise minus blind spot, sigma 25, 400 scenes, 3-seed means")
def gap_n2n_n2s_s25_n400():
    return _diff("n2n", "n2s", 25, 400)


@source("gap_n2n_n2s_s25_n6400", means="blind-spot gap: PSNR (dB) Noise2Noise minus blind spot, sigma 25, 6400 scenes, 3-seed means")
def gap_n2n_n2s_s25_n6400():
    return _diff("n2n", "n2s", 25, 6400)


@source("gap_n2c_n2s_scenes_min", means="smallest blind-spot gap (clean target minus blind spot, PSNR dB, 3-seed means) over 100, 400, 1600, 6400 scenes, sigma 25")
def gap_n2c_n2s_scenes_min():
    return min(_diff("n2c", "n2s", 25, n) for n in _cfg()["e2_scenes"]["scenes"])


@source("gap_n2c_n2s_scenes_max", means="largest blind-spot gap (clean target minus blind spot, PSNR dB, 3-seed means) over 100, 400, 1600, 6400 scenes, sigma 25")
def gap_n2c_n2s_scenes_max():
    return max(_diff("n2c", "n2s", 25, n) for n in _cfg()["e2_scenes"]["scenes"])


# =====================================================================================================================
# 3. Camera-shot budgets at sigma 25
# =====================================================================================================================

@source("psnr_n2c_avg16_b1700", means="PSNR (dB), 16-shot-average target, sigma 25, budget 1700 shots (100 scenes), mean over 3 seeds")
def psnr_n2c_avg16_b1700():
    return _psnr_b("n2c_avg16", 1700)


@source("psnr_n2c_avg16_b6800", means="PSNR (dB), 16-shot-average target, sigma 25, budget 6800 shots (400 scenes), mean over 3 seeds")
def psnr_n2c_avg16_b6800():
    return _psnr_b("n2c_avg16", 6800)


@source("psnr_n2c_avg16_b13600", means="PSNR (dB), 16-shot-average target, sigma 25, budget 13600 shots (800 scenes), mean over 3 seeds")
def psnr_n2c_avg16_b13600():
    return _psnr_b("n2c_avg16", 13600)


@source("psnr_n2c_avg4_b1700", means="PSNR (dB), 4-shot-average target, sigma 25, budget 1700 shots (340 scenes), mean over 3 seeds")
def psnr_n2c_avg4_b1700():
    return _psnr_b("n2c_avg4", 1700)


@source("psnr_n2c_avg4_b6800", means="PSNR (dB), 4-shot-average target, sigma 25, budget 6800 shots (1360 scenes), mean over 3 seeds")
def psnr_n2c_avg4_b6800():
    return _psnr_b("n2c_avg4", 6800)


@source("psnr_n2c_avg4_b13600", means="PSNR (dB), 4-shot-average target, sigma 25, budget 13600 shots (2720 scenes), mean over 3 seeds")
def psnr_n2c_avg4_b13600():
    return _psnr_b("n2c_avg4", 13600)


@source("psnr_n2n_b1700", means="PSNR (dB), Noise2Noise, sigma 25, budget 1700 shots (850 scenes), mean over 3 seeds")
def psnr_n2n_b1700():
    return _psnr_b("n2n", 1700)


@source("psnr_n2n_b6800", means="PSNR (dB), Noise2Noise, sigma 25, budget 6800 shots (3400 scenes), mean over 3 seeds")
def psnr_n2n_b6800():
    return _psnr_b("n2n", 6800)


@source("psnr_n2n_b13600", means="PSNR (dB), Noise2Noise, sigma 25, budget 13600 shots (6800 scenes), mean over 3 seeds")
def psnr_n2n_b13600():
    return _psnr_b("n2n", 13600)


@source("psnr_n2s_b1700", means="PSNR (dB), blind spot, sigma 25, budget 1700 shots (1700 scenes), mean over 3 seeds")
def psnr_n2s_b1700():
    return _psnr_b("n2s", 1700)


@source("psnr_n2s_b6800", means="PSNR (dB), blind spot, sigma 25, budget 6800 shots (6800 scenes), mean over 3 seeds")
def psnr_n2s_b6800():
    return _psnr_b("n2s", 6800)


@source("psnr_n2s_b13600", means="PSNR (dB), blind spot, sigma 25, budget 13600 shots (13600 scenes), mean over 3 seeds")
def psnr_n2s_b13600():
    return _psnr_b("n2s", 13600)


@source("psnrstd_n2c_avg16_b1700", means="sample std over 3 seeds of test PSNR (dB), 16-shot-average target, sigma 25, 1700 shots")
def psnrstd_n2c_avg16_b1700():
    return _std(_psnrs_budget("n2c_avg16", 1700))


@source("psnrstd_n2c_avg16_b6800", means="sample std over 3 seeds of test PSNR (dB), 16-shot-average target, sigma 25, 6800 shots")
def psnrstd_n2c_avg16_b6800():
    return _std(_psnrs_budget("n2c_avg16", 6800))


@source("psnrstd_n2c_avg16_b13600", means="sample std over 3 seeds of test PSNR (dB), 16-shot-average target, sigma 25, 13600 shots")
def psnrstd_n2c_avg16_b13600():
    return _std(_psnrs_budget("n2c_avg16", 13600))


@source("psnrstd_n2c_avg4_b1700", means="sample std over 3 seeds of test PSNR (dB), 4-shot-average target, sigma 25, 1700 shots")
def psnrstd_n2c_avg4_b1700():
    return _std(_psnrs_budget("n2c_avg4", 1700))


@source("psnrstd_n2c_avg4_b6800", means="sample std over 3 seeds of test PSNR (dB), 4-shot-average target, sigma 25, 6800 shots")
def psnrstd_n2c_avg4_b6800():
    return _std(_psnrs_budget("n2c_avg4", 6800))


@source("psnrstd_n2c_avg4_b13600", means="sample std over 3 seeds of test PSNR (dB), 4-shot-average target, sigma 25, 13600 shots")
def psnrstd_n2c_avg4_b13600():
    return _std(_psnrs_budget("n2c_avg4", 13600))


@source("psnrstd_n2n_b1700", means="sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 25, 1700 shots")
def psnrstd_n2n_b1700():
    return _std(_psnrs_budget("n2n", 1700))


@source("psnrstd_n2n_b6800", means="sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 25, 6800 shots")
def psnrstd_n2n_b6800():
    return _std(_psnrs_budget("n2n", 6800))


@source("psnrstd_n2n_b13600", means="sample std over 3 seeds of test PSNR (dB), Noise2Noise, sigma 25, 13600 shots")
def psnrstd_n2n_b13600():
    return _std(_psnrs_budget("n2n", 13600))


@source("psnrstd_n2s_b1700", means="sample std over 3 seeds of test PSNR (dB), blind spot, sigma 25, 1700 shots")
def psnrstd_n2s_b1700():
    return _std(_psnrs_budget("n2s", 1700))


@source("psnrstd_n2s_b6800", means="sample std over 3 seeds of test PSNR (dB), blind spot, sigma 25, 6800 shots")
def psnrstd_n2s_b6800():
    return _std(_psnrs_budget("n2s", 6800))


@source("psnrstd_n2s_b13600", means="sample std over 3 seeds of test PSNR (dB), blind spot, sigma 25, 13600 shots")
def psnrstd_n2s_b13600():
    return _std(_psnrs_budget("n2s", 13600))


@source("ssim_n2c_avg16_b1700", means="SSIM, 16-shot-average target, sigma 25, 1700 shots, mean over 3 seeds")
def ssim_n2c_avg16_b1700():
    return _mean(_ssims_budget("n2c_avg16", 1700))


@source("ssim_n2c_avg16_b6800", means="SSIM, 16-shot-average target, sigma 25, 6800 shots, mean over 3 seeds")
def ssim_n2c_avg16_b6800():
    return _mean(_ssims_budget("n2c_avg16", 6800))


@source("ssim_n2c_avg16_b13600", means="SSIM, 16-shot-average target, sigma 25, 13600 shots, mean over 3 seeds")
def ssim_n2c_avg16_b13600():
    return _mean(_ssims_budget("n2c_avg16", 13600))


@source("ssim_n2c_avg4_b1700", means="SSIM, 4-shot-average target, sigma 25, 1700 shots, mean over 3 seeds")
def ssim_n2c_avg4_b1700():
    return _mean(_ssims_budget("n2c_avg4", 1700))


@source("ssim_n2c_avg4_b6800", means="SSIM, 4-shot-average target, sigma 25, 6800 shots, mean over 3 seeds")
def ssim_n2c_avg4_b6800():
    return _mean(_ssims_budget("n2c_avg4", 6800))


@source("ssim_n2c_avg4_b13600", means="SSIM, 4-shot-average target, sigma 25, 13600 shots, mean over 3 seeds")
def ssim_n2c_avg4_b13600():
    return _mean(_ssims_budget("n2c_avg4", 13600))


@source("ssim_n2n_b1700", means="SSIM, Noise2Noise, sigma 25, 1700 shots, mean over 3 seeds")
def ssim_n2n_b1700():
    return _mean(_ssims_budget("n2n", 1700))


@source("ssim_n2n_b6800", means="SSIM, Noise2Noise, sigma 25, 6800 shots, mean over 3 seeds")
def ssim_n2n_b6800():
    return _mean(_ssims_budget("n2n", 6800))


@source("ssim_n2n_b13600", means="SSIM, Noise2Noise, sigma 25, 13600 shots, mean over 3 seeds")
def ssim_n2n_b13600():
    return _mean(_ssims_budget("n2n", 13600))


@source("ssim_n2s_b1700", means="SSIM, blind spot, sigma 25, 1700 shots, mean over 3 seeds")
def ssim_n2s_b1700():
    return _mean(_ssims_budget("n2s", 1700))


@source("ssim_n2s_b6800", means="SSIM, blind spot, sigma 25, 6800 shots, mean over 3 seeds")
def ssim_n2s_b6800():
    return _mean(_ssims_budget("n2s", 6800))


@source("ssim_n2s_b13600", means="SSIM, blind spot, sigma 25, 13600 shots, mean over 3 seeds")
def ssim_n2s_b13600():
    return _mean(_ssims_budget("n2s", 13600))


# Ties among strategies with at least two shots per scene --------------------------------------------------------------

@source("budget_multi_psnr_min", means="lowest 3-seed mean PSNR (dB) among the 9 settings {n2n, avg4, avg16} x {1700, 6800, 13600 shots}, sigma 25")
def budget_multi_psnr_min():
    return min(_multi_means())


@source("budget_multi_psnr_max", means="highest 3-seed mean PSNR (dB) among the 9 settings {n2n, avg4, avg16} x {1700, 6800, 13600 shots}, sigma 25")
def budget_multi_psnr_max():
    return max(_multi_means())


@source("budget_multi_span", means="max minus min 3-seed mean PSNR (dB) over all 9 settings {n2n, avg4, avg16} x {1700, 6800, 13600 shots}, sigma 25")
def budget_multi_span():
    return max(_multi_means()) - min(_multi_means())


@source("budget_multi_span_b1700", means="max minus min 3-seed mean PSNR (dB) among n2n, avg4, avg16 at 1700 shots, sigma 25")
def budget_multi_span_b1700():
    return max(_multi_means([1700])) - min(_multi_means([1700]))


@source("budget_multi_span_b6800", means="max minus min 3-seed mean PSNR (dB) among n2n, avg4, avg16 at 6800 shots, sigma 25")
def budget_multi_span_b6800():
    return max(_multi_means([6800])) - min(_multi_means([6800]))


@source("budget_multi_span_b13600", means="max minus min 3-seed mean PSNR (dB) among n2n, avg4, avg16 at 13600 shots, sigma 25")
def budget_multi_span_b13600():
    return max(_multi_means([13600])) - min(_multi_means([13600]))


@source("diff_n2n_avg4_b1700", means="PSNR (dB) Noise2Noise minus 4-shot-average target, 1700 shots, sigma 25, 3-seed means")
def diff_n2n_avg4_b1700():
    return _psnr_b("n2n", 1700) - _psnr_b("n2c_avg4", 1700)


@source("diff_n2n_avg4_b6800", means="PSNR (dB) Noise2Noise minus 4-shot-average target, 6800 shots, sigma 25, 3-seed means")
def diff_n2n_avg4_b6800():
    return _psnr_b("n2n", 6800) - _psnr_b("n2c_avg4", 6800)


@source("diff_n2n_avg4_b13600", means="PSNR (dB) Noise2Noise minus 4-shot-average target, 13600 shots, sigma 25, 3-seed means")
def diff_n2n_avg4_b13600():
    return _psnr_b("n2n", 13600) - _psnr_b("n2c_avg4", 13600)


@source("diff_n2n_avg16_b1700", means="PSNR (dB) Noise2Noise minus 16-shot-average target, 1700 shots, sigma 25, 3-seed means")
def diff_n2n_avg16_b1700():
    return _psnr_b("n2n", 1700) - _psnr_b("n2c_avg16", 1700)


@source("diff_n2n_avg16_b6800", means="PSNR (dB) Noise2Noise minus 16-shot-average target, 6800 shots, sigma 25, 3-seed means")
def diff_n2n_avg16_b6800():
    return _psnr_b("n2n", 6800) - _psnr_b("n2c_avg16", 6800)


@source("diff_n2n_avg16_b13600", means="PSNR (dB) Noise2Noise minus 16-shot-average target, 13600 shots, sigma 25, 3-seed means")
def diff_n2n_avg16_b13600():
    return _psnr_b("n2n", 13600) - _psnr_b("n2c_avg16", 13600)


# Blind spot against multi-shot strategies -----------------------------------------------------------------------------

@source("gap_n2n_n2s_b1700", means="PSNR (dB) Noise2Noise minus blind spot at 1700 shots, sigma 25, 3-seed means")
def gap_n2n_n2s_b1700():
    return _psnr_b("n2n", 1700) - _psnr_b("n2s", 1700)


@source("gap_n2n_n2s_b6800", means="PSNR (dB) Noise2Noise minus blind spot at 6800 shots, sigma 25, 3-seed means")
def gap_n2n_n2s_b6800():
    return _psnr_b("n2n", 6800) - _psnr_b("n2s", 6800)


@source("gap_n2n_n2s_b13600", means="PSNR (dB) Noise2Noise minus blind spot at 13600 shots, sigma 25, 3-seed means")
def gap_n2n_n2s_b13600():
    return _psnr_b("n2n", 13600) - _psnr_b("n2s", 13600)


@source("gap_budget_blind_min", means="smallest PSNR lead (dB) of any of n2n, avg4, avg16 over blind spot at the same budget (1700, 6800, 13600 shots), sigma 25, 3-seed means")
def gap_budget_blind_min():
    return min(_blind_budget_gaps())


@source("gap_budget_blind_max", means="largest PSNR lead (dB) of any of n2n, avg4, avg16 over blind spot at the same budget (1700, 6800, 13600 shots), sigma 25, 3-seed means")
def gap_budget_blind_max():
    return max(_blind_budget_gaps())


@source("diff_n2n100_n2s13600", means="PSNR (dB) Noise2Noise with 100 scenes (200 shots) minus blind spot with 13600 scenes (13600 shots), sigma 25, 3-seed means")
def diff_n2n100_n2s13600():
    return _psnr("n2n", 25, 100) - _psnr_b("n2s", 13600)


@source("diffssim_n2n100_n2s13600", means="SSIM Noise2Noise with 100 scenes (200 shots) minus blind spot with 13600 shots, sigma 25, 3-seed means")
def diffssim_n2n100_n2s13600():
    return _ssim("n2n", 25, 100) - _mean(_ssims_budget("n2s", 13600))


@source("shotratio_n2s13600_n2n100", means="camera shots of blind spot at 13600 scenes divided by camera shots of Noise2Noise at 100 scenes")
def shotratio_n2s13600_n2n100():
    return _only(r["shots"] for r in _runs_budget("n2s", 13600)) / _only(r["shots"] for r in _runs("n2n", 25, 100))


# How far each curve moves ---------------------------------------------------------------------------------------------

@source("range_scenes_n2n_from400", means="Noise2Noise, sigma 25: max minus min 3-seed mean PSNR (dB) over 400, 1600, 6400 scenes (100 scenes left out)")
def range_scenes_n2n_from400():
    e2 = _cfg()["e2_scenes"]
    ms = [_psnr("n2n", e2["sigma"], n) for n in e2["scenes"] if n >= 400]
    return max(ms) - min(ms)


@source("range_allscenes_n2s", means="blind spot, sigma 25: max minus min 3-seed mean PSNR (dB) over all 7 scene counts run (100 to 13600; scene and budget experiments)")
def range_allscenes_n2s():
    ns = sorted({r["scenes"] for r in _all_runs() if r["method"] == "n2s" and r["sigma"] == 25})
    assert len(ns) == 7, ns
    ms = [_psnr("n2s", 25, n) for n in ns]
    return max(ms) - min(ms)


@source("scene_ratio_n2s_all", means="blind spot, sigma 25: largest divided by smallest scene count run (13600 / 100)")
def scene_ratio_n2s_all():
    ns = [r["scenes"] for r in _all_runs() if r["method"] == "n2s" and r["sigma"] == 25]
    return max(ns) / min(ns)


@source("range_budget_n2c_avg16", means="16-shot-average target, sigma 25: max minus min 3-seed mean PSNR (dB) over budgets 1700, 6800, 13600 shots")
def range_budget_n2c_avg16():
    ms = [_psnr_b("n2c_avg16", b) for b in _cfg()["e3_shots"]["shots"]]
    return max(ms) - min(ms)


@source("range_budget_n2c_avg4", means="4-shot-average target, sigma 25: max minus min 3-seed mean PSNR (dB) over budgets 1700, 6800, 13600 shots")
def range_budget_n2c_avg4():
    ms = [_psnr_b("n2c_avg4", b) for b in _cfg()["e3_shots"]["shots"]]
    return max(ms) - min(ms)


@source("range_budget_n2n", means="Noise2Noise, sigma 25: max minus min 3-seed mean PSNR (dB) over budgets 1700, 6800, 13600 shots")
def range_budget_n2n():
    ms = [_psnr_b("n2n", b) for b in _cfg()["e3_shots"]["shots"]]
    return max(ms) - min(ms)


@source("range_budget_n2s", means="blind spot, sigma 25: max minus min 3-seed mean PSNR (dB) over budgets 1700, 6800, 13600 shots")
def range_budget_n2s():
    ms = [_psnr_b("n2s", b) for b in _cfg()["e3_shots"]["shots"]]
    return max(ms) - min(ms)


@source("diff_n2n_avg16_n100", means="PSNR (dB) Noise2Noise (200 shots) minus 16-shot-average target (1700 shots), both with 100 scenes, sigma 25, 3-seed means")
def diff_n2n_avg16_n100():
    return _psnr("n2n", 25, 100) - _psnr("n2c_avg16", 25, 100)


@source("budget_multi_ssim_span", means="max minus min 3-seed mean SSIM over all 9 settings {n2n, avg4, avg16} x {1700, 6800, 13600 shots}, sigma 25")
def budget_multi_ssim_span():
    ms = [_mean(_ssims_budget(m, b)) for b in _cfg()["e3_shots"]["shots"] for m in _MULTI]
    return max(ms) - min(ms)


@source("diffssim_n2s_wavelet_s15", means="SSIM blind spot (1600 scenes, 3-seed mean) minus wavelet shrinkage, sigma 15; positive = blind spot better")
def diffssim_n2s_wavelet_s15():
    return _diffssim("n2s", "wavelet", 15)


@source("diffssim_n2s_wavelet_s25", means="SSIM blind spot (1600 scenes, 3-seed mean) minus wavelet shrinkage, sigma 25; positive = blind spot better")
def diffssim_n2s_wavelet_s25():
    return _diffssim("n2s", "wavelet", 25)


@source("diffssim_n2s_wavelet_s50", means="SSIM blind spot (1600 scenes, 3-seed mean) minus wavelet shrinkage, sigma 50; positive = blind spot better")
def diffssim_n2s_wavelet_s50():
    return _diffssim("n2s", "wavelet", 50)


# Same-seed differences: the extremes behind "in every seed" statements ------------------------------------------------

@source("seeddiff_n2n_n2c_n1600_min", means="smallest same-seed PSNR difference (dB) n2n minus n2c over sigma 15, 25, 50 x 3 seeds, 1600 scenes")
def seeddiff_n2n_n2c_n1600_min():
    return min(d for s in _cfg()["e1_noise"]["sigmas"] for d in _paired("n2n", "n2c", s))


@source("seeddiff_n2n_n2c_n1600_max", means="largest same-seed PSNR difference (dB) n2n minus n2c over sigma 15, 25, 50 x 3 seeds, 1600 scenes")
def seeddiff_n2n_n2c_n1600_max():
    return max(d for s in _cfg()["e1_noise"]["sigmas"] for d in _paired("n2n", "n2c", s))


@source("seeddiff_n2n_n2c_s25_n100_min", means="most negative same-seed PSNR difference (dB) n2n minus n2c over 3 seeds, sigma 25, 100 scenes")
def seeddiff_n2n_n2c_s25_n100_min():
    return min(_paired("n2n", "n2c", 25, 100))


@source("seeddiff_n2n_n2c_s25_n100_max", means="least negative same-seed PSNR difference (dB) n2n minus n2c over 3 seeds, sigma 25, 100 scenes")
def seeddiff_n2n_n2c_s25_n100_max():
    return max(_paired("n2n", "n2c", 25, 100))


@source("seeddiff_scenes100_400_n2n_min", means="most negative same-seed PSNR difference (dB) Noise2Noise 100 scenes minus 400 scenes over 3 seeds, sigma 25")
def seeddiff_scenes100_400_n2n_min():
    return min(a - b for a, b in zip(_psnrs("n2n", 25, 100), _psnrs("n2n", 25, 400)))


@source("seeddiff_scenes100_400_n2n_max", means="least negative same-seed PSNR difference (dB) Noise2Noise 100 scenes minus 400 scenes over 3 seeds, sigma 25")
def seeddiff_scenes100_400_n2n_max():
    return max(a - b for a, b in zip(_psnrs("n2n", 25, 100), _psnrs("n2n", 25, 400)))


@source("seeddiff_scenes100_6400_n2n_min", means="most negative same-seed PSNR difference (dB) Noise2Noise 100 scenes minus 6400 scenes over 3 seeds, sigma 25")
def seeddiff_scenes100_6400_n2n_min():
    return min(a - b for a, b in zip(_psnrs("n2n", 25, 100), _psnrs("n2n", 25, 6400)))


@source("seeddiff_scenes100_6400_n2n_max", means="least negative same-seed PSNR difference (dB) Noise2Noise 100 scenes minus 6400 scenes over 3 seeds, sigma 25")
def seeddiff_scenes100_6400_n2n_max():
    return max(a - b for a, b in zip(_psnrs("n2n", 25, 100), _psnrs("n2n", 25, 6400)))


@source("seeddiff_budget_multi_absmax", means="largest same-seed absolute PSNR difference (dB) between any two of n2n, avg4, avg16 at the same budget, over 3 budgets x 3 seeds, sigma 25")
def seeddiff_budget_multi_absmax():
    out = []
    for b in _cfg()["e3_shots"]["shots"]:
        for values in zip(*(_psnrs_budget(m, b) for m in _MULTI)):  # one tuple per seed
            out.append(max(values) - min(values))
    return max(out)


@source("seeddiff_n2n100_n2s13600_min", means="smallest same-seed PSNR lead (dB) of Noise2Noise at 100 scenes over blind spot at 13600 scenes, 3 seeds, sigma 25")
def seeddiff_n2n100_n2s13600_min():
    return min(a - b for a, b in zip(_psnrs("n2n", 25, 100), _psnrs_budget("n2s", 13600)))


@source("seeddiff_n2s_nlm_s25_min", means="most negative PSNR difference (dB) of one blind-spot seed (1600 scenes) minus non-local means, sigma 25")
def seeddiff_n2s_nlm_s25_min():
    return min(_psnrs("n2s", 25, 1600)) - _psnr("nlm", 25)


@source("seeddiff_n2s_nlm_s25_max", means="least negative PSNR difference (dB) of one blind-spot seed (1600 scenes) minus non-local means, sigma 25")
def seeddiff_n2s_nlm_s25_max():
    return max(_psnrs("n2s", 25, 1600)) - _psnr("nlm", 25)


# =====================================================================================================================
# 4. Seed variation
# =====================================================================================================================

@source("psnrstd_learned_max", means="largest sample std over 3 seeds of test PSNR (dB) among all 30 learned settings")
def psnrstd_learned_max():
    return max(_std(v) for v in _learned_settings())


@source("psnrrange_learned_max", means="largest max-minus-min test PSNR (dB) over the 3 seeds of one setting, among all 30 learned settings")
def psnrrange_learned_max():
    return max(max(v) - min(v) for v in _learned_settings())


# =====================================================================================================================
# 5. Data, training and baseline settings
# =====================================================================================================================

@source("n_train_pool", means="number of COCO train2017 images in the training pool (experiments/prepare.py)")
def n_train_pool():
    return int(_code("experiments/prepare.py", r"S, N_TRAIN, N_TEST = \d+, (\d+), \d+"))


@source("n_test", means="number of COCO val2017 test images scored in every run")
def n_test():
    return _only(r["n_test"] for r in _all_runs())


@source("img_size", means="side length in pixels of the square RGB images (experiments/prepare.py)")
def img_size():
    return int(_code("experiments/prepare.py", r"S, N_TRAIN, N_TEST = (\d+), \d+, \d+"))


@source("noise_scale_max", means="pixel scale on which sigma is given: sigma is divided by this value in train.py")
def noise_scale_max():
    return int(_code("experiments/train.py", r"sig = a\.sigma / (\d+)"))


@source("sigma_low", means="lowest noise standard deviation (0-255 scale) in the noise-level experiment")
def sigma_low():
    return min(_cfg()["e1_noise"]["sigmas"])


@source("sigma_mid", means="middle noise standard deviation (0-255 scale); the only one used for the scene-count and shot-budget experiments")
def sigma_mid():
    mid = sorted(_cfg()["e1_noise"]["sigmas"])[1]
    assert mid == _cfg()["e2_scenes"]["sigma"] == _cfg()["e3_shots"]["sigma"]
    return mid


@source("sigma_high", means="highest noise standard deviation (0-255 scale) in the noise-level experiment; also the qualitative setting")
def sigma_high():
    high = max(_cfg()["e1_noise"]["sigmas"])
    assert high == _cfg()["qualitative"]["sigma"]
    return high


@source("scenes_e1", means="training scenes in the noise-level experiment (config e1_noise.scenes)")
def scenes_e1():
    return _cfg()["e1_noise"]["scenes"]


@source("scenes_min", means="smallest training-scene count in the scene-count experiment")
def scenes_min():
    return min(_cfg()["e2_scenes"]["scenes"])


@source("scenes_second", means="second-smallest training-scene count in the scene-count experiment")
def scenes_second():
    return sorted(_cfg()["e2_scenes"]["scenes"])[1]


@source("scenes_max", means="largest training-scene count in the scene-count experiment (not the largest blind-spot budget run)")
def scenes_max():
    return max(_cfg()["e2_scenes"]["scenes"])


@source("scene_ratio", means="largest divided by smallest training-scene count in the scene-count experiment")
def scene_ratio():
    return max(_cfg()["e2_scenes"]["scenes"]) / min(_cfg()["e2_scenes"]["scenes"])


@source("budget_low", means="smallest camera-shot budget in the shot-budget experiment")
def budget_low():
    return min(_cfg()["e3_shots"]["shots"])


@source("budget_mid", means="middle camera-shot budget in the shot-budget experiment")
def budget_mid():
    return sorted(_cfg()["e3_shots"]["shots"])[1]


@source("budget_high", means="largest camera-shot budget in the shot-budget experiment")
def budget_high():
    return max(_cfg()["e3_shots"]["shots"])


@source("avg_k_small", means="K of the smaller averaged-target strategy (n2c_avg4): shots whose average the target noise level corresponds to")
def avg_k_small():
    return min(_avg_ks())


@source("avg_k_large", means="K of the larger averaged-target strategy (n2c_avg16)")
def avg_k_large():
    return max(_avg_ks())


@source("target_sigma_avg4", means="noise std (0-255 scale) of the simulated 4-shot-average target at sigma 25: sigma / sqrt(4)")
def target_sigma_avg4():
    import math
    return _cfg()["e3_shots"]["sigma"] / math.sqrt(min(_avg_ks()))


@source("target_sigma_avg16", means="noise std (0-255 scale) of the simulated 16-shot-average target at sigma 25: sigma / sqrt(16)")
def target_sigma_avg16():
    import math
    return _cfg()["e3_shots"]["sigma"] / math.sqrt(max(_avg_ks()))


@source("shots_per_scene_n2c", means="camera shots counted per training scene, clean-target runs (counts the input shot only; the clean target is not counted)")
def shots_per_scene_n2c():
    return _shots_per_scene("n2c")


@source("shots_per_scene_n2n", means="camera shots per training scene, Noise2Noise")
def shots_per_scene_n2n():
    return _shots_per_scene("n2n")


@source("shots_per_scene_n2s", means="camera shots per training scene, blind spot")
def shots_per_scene_n2s():
    return _shots_per_scene("n2s")


@source("shots_per_scene_avg4", means="camera shots per training scene, 4-shot-average target (1 input + 4 for the target)")
def shots_per_scene_avg4():
    return _shots_per_scene("n2c_avg4")


@source("shots_per_scene_avg16", means="camera shots per training scene, 16-shot-average target (1 input + 16 for the target)")
def shots_per_scene_avg16():
    return _shots_per_scene("n2c_avg16")


@source("shots_n2n_n100", means="camera shots used by Noise2Noise with 100 training scenes")
def shots_n2n_n100():
    return _only(r["shots"] for r in _runs("n2n", 25, 100))


@source("shots_n2n_n400", means="camera shots used by Noise2Noise with 400 training scenes (sigma 25 scene-count runs)")
def shots_n2n_n400():
    return _only(r["shots"] for r in _runs("n2n", 25, 400))


@source("scenes_avg16_b1700", means="training scenes of the 16-shot-average target at 1700 shots")
def scenes_avg16_b1700():
    return _scenes_at_budget("n2c_avg16", 1700)


@source("scenes_avg16_b6800", means="training scenes of the 16-shot-average target at 6800 shots")
def scenes_avg16_b6800():
    return _scenes_at_budget("n2c_avg16", 6800)


@source("scenes_avg16_b13600", means="training scenes of the 16-shot-average target at 13600 shots")
def scenes_avg16_b13600():
    return _scenes_at_budget("n2c_avg16", 13600)


@source("scenes_avg4_b1700", means="training scenes of the 4-shot-average target at 1700 shots")
def scenes_avg4_b1700():
    return _scenes_at_budget("n2c_avg4", 1700)


@source("scenes_avg4_b6800", means="training scenes of the 4-shot-average target at 6800 shots")
def scenes_avg4_b6800():
    return _scenes_at_budget("n2c_avg4", 6800)


@source("scenes_avg4_b13600", means="training scenes of the 4-shot-average target at 13600 shots")
def scenes_avg4_b13600():
    return _scenes_at_budget("n2c_avg4", 13600)


@source("scenes_n2n_b1700", means="training scenes of Noise2Noise at 1700 shots")
def scenes_n2n_b1700():
    return _scenes_at_budget("n2n", 1700)


@source("scenes_n2n_b6800", means="training scenes of Noise2Noise at 6800 shots")
def scenes_n2n_b6800():
    return _scenes_at_budget("n2n", 6800)


@source("scenes_n2n_b13600", means="training scenes of Noise2Noise at 13600 shots")
def scenes_n2n_b13600():
    return _scenes_at_budget("n2n", 13600)


@source("scenes_n2s_b1700", means="training scenes of blind spot at 1700 shots")
def scenes_n2s_b1700():
    return _scenes_at_budget("n2s", sorted(_cfg()["e3_shots"]["shots"])[0])  # smallest configured budget


@source("scenes_n2s_b6800", means="training scenes of blind spot at 6800 shots")
def scenes_n2s_b6800():
    return _scenes_at_budget("n2s", sorted(_cfg()["e3_shots"]["shots"])[1])  # middle configured budget


@source("scenes_n2s_b13600", means="training scenes of blind spot at 13600 shots")
def scenes_n2s_b13600():
    return _scenes_at_budget("n2s", sorted(_cfg()["e3_shots"]["shots"])[2])  # largest configured budget


@source("n_seeds", means="number of training seeds per learned setting")
def n_seeds():
    return len(_cfg()["seeds"])


@source("n_runs_total", means="number of scored runs in results/runs.jsonl (learned and non-learned, incl. the noisy input)")
def n_runs_total():
    return len({r["run"] for r in _all_runs()})


@source("n_runs_learned", means="number of trained and scored U-Net runs")
def n_runs_learned():
    return sum(1 for r in _all_runs() if r["method"] not in _CLASSICAL)


@source("n_settings_learned", means="number of distinct learned settings (method, sigma, scene count)")
def n_settings_learned():
    return len(_learned_settings())


@source("unet_params", means="trainable parameters of the U-Net, identical in all learned runs")
def unet_params():
    return _only(r["params"] for r in _all_runs() if "params" in r)


@source("unet_params_m", means="trainable parameters of the U-Net in millions, identical in all learned runs")
def unet_params_m():
    return _only(r["params"] for r in _all_runs() if "params" in r) / 1e6


@source("unet_width", means="channels of the first U-Net level (config width)")
def unet_width():
    return _cfg()["width"]


@source("unet_width_max", means="channels of the deepest U-Net level: 8 times the config width (train.py)")
def unet_width_max():
    factor = int(_code("experiments/train.py", r"c = \[w, 2 \* w, 4 \* w, (\d+) \* w\]"))
    return factor * _cfg()["width"]


@source("unet_downsamplings", means="number of 2x max-pool downsamplings in the U-Net (train.py)")
def unet_downsamplings():
    return load("experiments/train.py").count("F.max_pool2d(")


@source("leaky_slope", means="negative slope of the LeakyReLU activations in the U-Net (train.py)")
def leaky_slope():
    return float(_code("experiments/train.py", r"nn\.LeakyReLU\(([\d.]+), inplace=True\)"))


@source("iters", means="training iterations of every learned run")
def iters():
    n = _only(r["iters"] for r in _all_runs() if "iters" in r)
    assert n == _cfg()["iters"]
    return n


@source("batch_size", means="training batch size (config batch)")
def batch_size():
    return _cfg()["batch"]


@source("crop_size", means="side length in pixels of the training crops (config crop)")
def crop_size():
    return _cfg()["crop"]


@source("learning_rate", means="peak Adam learning rate (config lr)")
def learning_rate():
    return _cfg()["lr"]


@source("learning_rate_e4", means="peak Adam learning rate in units of 1e-4 (the mantissa when written as x times 10^-4)")
def learning_rate_e4():
    return _cfg()["lr"] * 1e4


@source("warmup_iters", means="linear learning-rate warmup length in iterations (config warmup)")
def warmup_iters():
    return _cfg()["warmup"]


@source("grad_clip", means="gradient-norm clipping threshold (config clip)")
def grad_clip():
    return _cfg()["clip"]


@source("flip_prob", means="probability of the horizontal flip, drawn once per batch (train.py)")
def flip_prob():
    return float(_code("experiments/train.py", r"torch\.rand\(1, generator=gen, device=dev\)\.item\(\) < ([\d.]+)"))


@source("swap_prob", means="probability, per sample, of swapping input and target shot in Noise2Noise (train.py)")
def swap_prob():
    return float(_code("experiments/train.py", r"swap = \(torch\.rand\(bs, 1, 1, 1, device=dev, generator=gen\) < ([\d.]+)\)"))


@source("blind_frac_pct", means="blind spot: percent probability that a pixel is masked (config blind_frac times 100)")
def blind_frac_pct():
    return 100 * _cfg()["blind_frac"]


@source("blind_window", means="blind spot: side length in pixels of the square neighbor window used for replacement (train.py randint range)")
def blind_window():
    import re
    lo, hi = _only(re.findall(r"d[xy] = torch\.randint\((-?\d+), (\d+),", load("experiments/train.py")))
    return int(hi) - int(lo)


@source("test_noise_seed", means="base seed of the fixed test noise (generator seed is this plus sigma)")
def test_noise_seed():
    return _cfg()["test_noise_seed"]


@source("nlm_h_factor", means="non-local means: filter strength h as a multiple of the true sigma (classical.py)")
def nlm_h_factor():
    return float(_code("experiments/classical.py", r"h=([\d.]+) \* sig"))


@source("nlm_patch_size", means="non-local means: patch side length in pixels (classical.py)")
def nlm_patch_size():
    return int(_code("experiments/classical.py", r"patch_size=(\d+)"))


@source("nlm_patch_distance", means="non-local means: maximum patch search distance in pixels (classical.py)")
def nlm_patch_distance():
    return int(_code("experiments/classical.py", r"patch_distance=(\d+)"))


# =====================================================================================================================
# 6. Qualitative cases (sigma 50, 1600 scenes, seed 0 only; single images, not averages)
# =====================================================================================================================

@source("qual_seed", means="training seed whose outputs are shown in the qualitative cases")
def qual_seed():
    return load("results/qual/cases.json")["seed"]


@source("qual_pct_low", means="lowest percentile of per-image PSNR (n2n minus n2c) used to pick a qualitative case")
def qual_pct_low():
    return min(c["percentile"] for c in load("results/qual/cases.json")["cases"])


@source("qual_pct_mid", means="middle percentile of per-image PSNR (n2n minus n2c) used to pick a qualitative case")
def qual_pct_mid():
    return sorted(c["percentile"] for c in load("results/qual/cases.json")["cases"])[1]


@source("qual_pct_high", means="highest percentile of per-image PSNR (n2n minus n2c) used to pick a qualitative case")
def qual_pct_high():
    return max(c["percentile"] for c in load("results/qual/cases.json")["cases"])


@source("qual_diff_p10", means="one image (10th-percentile case): PSNR (dB) n2n minus n2c, sigma 50, 1600 scenes, seed 0")
def qual_diff_p10():
    return _case(10)["psnr_diff"]


@source("qual_diff_p50", means="one image (50th-percentile case): PSNR (dB) n2n minus n2c, sigma 50, 1600 scenes, seed 0")
def qual_diff_p50():
    return _case(50)["psnr_diff"]


@source("qual_diff_p90", means="one image (90th-percentile case): PSNR (dB) n2n minus n2c, sigma 50, 1600 scenes, seed 0")
def qual_diff_p90():
    return _case(90)["psnr_diff"]


@source("qual_psnr_n2c_p10", means="one image (10th-percentile case): PSNR (dB) of clean target, sigma 50, 1600 scenes, seed 0")
def qual_psnr_n2c_p10():
    return _case(10)["scores"]["n2c"]["psnr"]


@source("qual_psnr_n2n_p10", means="one image (10th-percentile case): PSNR (dB) of Noise2Noise, sigma 50, 1600 scenes, seed 0")
def qual_psnr_n2n_p10():
    return _case(10)["scores"]["n2n"]["psnr"]


@source("qual_psnr_n2s_p10", means="one image (10th-percentile case): PSNR (dB) of blind spot, sigma 50, 1600 scenes, seed 0")
def qual_psnr_n2s_p10():
    return _case(10)["scores"]["n2s"]["psnr"]


@source("qual_psnr_nlm_p10", means="one image (10th-percentile case): PSNR (dB) of non-local means, sigma 50")
def qual_psnr_nlm_p10():
    return _case(10)["scores"]["nlm"]["psnr"]


@source("qual_psnr_wavelet_p10", means="one image (10th-percentile case): PSNR (dB) of wavelet shrinkage, sigma 50")
def qual_psnr_wavelet_p10():
    return _case(10)["scores"]["wavelet"]["psnr"]


@source("qual_psnr_noisy_p10", means="one image (10th-percentile case): PSNR (dB) of the noisy input, sigma 50")
def qual_psnr_noisy_p10():
    return _case(10)["scores"]["noisy"]["psnr"]


@source("qual_psnr_n2c_p50", means="one image (50th-percentile case): PSNR (dB) of clean target, sigma 50, 1600 scenes, seed 0")
def qual_psnr_n2c_p50():
    return _case(50)["scores"]["n2c"]["psnr"]


@source("qual_psnr_n2n_p50", means="one image (50th-percentile case): PSNR (dB) of Noise2Noise, sigma 50, 1600 scenes, seed 0")
def qual_psnr_n2n_p50():
    return _case(50)["scores"]["n2n"]["psnr"]


@source("qual_psnr_n2s_p50", means="one image (50th-percentile case): PSNR (dB) of blind spot, sigma 50, 1600 scenes, seed 0")
def qual_psnr_n2s_p50():
    return _case(50)["scores"]["n2s"]["psnr"]


@source("qual_psnr_nlm_p50", means="one image (50th-percentile case): PSNR (dB) of non-local means, sigma 50")
def qual_psnr_nlm_p50():
    return _case(50)["scores"]["nlm"]["psnr"]


@source("qual_psnr_wavelet_p50", means="one image (50th-percentile case): PSNR (dB) of wavelet shrinkage, sigma 50")
def qual_psnr_wavelet_p50():
    return _case(50)["scores"]["wavelet"]["psnr"]


@source("qual_psnr_noisy_p50", means="one image (50th-percentile case): PSNR (dB) of the noisy input, sigma 50")
def qual_psnr_noisy_p50():
    return _case(50)["scores"]["noisy"]["psnr"]


@source("qual_psnr_n2c_p90", means="one image (90th-percentile case): PSNR (dB) of clean target, sigma 50, 1600 scenes, seed 0")
def qual_psnr_n2c_p90():
    return _case(90)["scores"]["n2c"]["psnr"]


@source("qual_psnr_n2n_p90", means="one image (90th-percentile case): PSNR (dB) of Noise2Noise, sigma 50, 1600 scenes, seed 0")
def qual_psnr_n2n_p90():
    return _case(90)["scores"]["n2n"]["psnr"]


@source("qual_psnr_n2s_p90", means="one image (90th-percentile case): PSNR (dB) of blind spot, sigma 50, 1600 scenes, seed 0")
def qual_psnr_n2s_p90():
    return _case(90)["scores"]["n2s"]["psnr"]


@source("qual_psnr_nlm_p90", means="one image (90th-percentile case): PSNR (dB) of non-local means, sigma 50")
def qual_psnr_nlm_p90():
    return _case(90)["scores"]["nlm"]["psnr"]


@source("qual_psnr_wavelet_p90", means="one image (90th-percentile case): PSNR (dB) of wavelet shrinkage, sigma 50")
def qual_psnr_wavelet_p90():
    return _case(90)["scores"]["wavelet"]["psnr"]


@source("qual_psnr_noisy_p90", means="one image (90th-percentile case): PSNR (dB) of the noisy input, sigma 50")
def qual_psnr_noisy_p90():
    return _case(90)["scores"]["noisy"]["psnr"]


# =====================================================================================================================
# 7. Statistical tests (statistician). Everything below tests TRAINING-SEED variation on the fixed 200-image test set.
#
# Keys, for a comparison id <cid> (listed with its verdict in .scientistcrew/stats.json):
#   p_<cid>       two-sided p-value of the difference a minus b
#   cilo_<cid>    lower end of the 95% t interval of the mean difference a minus b
#   cihi_<cid>    upper end of that interval
#   dz_<cid>      Cohen's dz of the per-seed differences (3 seeds: a very noisy effect size)
#   ptost_<cid>   p-value of the equivalence test (two one-sided t-tests) with margin _TIE_MARGIN_DB
# Ids ending in _ssim compare SSIM; all others compare PSNR in dB.
# The sign-flip test cannot go below 0.25 with 3 seeds, so every test here is a t-test (2 degrees of freedom).
#
# Intervals: scientistcrew_stats.diff_ci95_low/high are NOT used. With 3 seeds they returned the smallest and largest
# per-seed difference, which is not a 95% interval and excluded zero where the t-test gave p > 0.05. The t interval
# below inverts the same t-test as the p-values, so it excludes zero exactly when p < 0.05.
# =====================================================================================================================

from scientistcrew_stats import paired_t_p, cohens_dz

_TIE_MARGIN_DB = 0.2  # the authors' tie threshold for PSNR (brief); a parameter of the test, not a result


def _t_ci95(a, b, side):
    """Mean of a - b plus side (-1 or +1) times the half-width of its 95% t interval, for exactly 3 paired values."""
    d = [x - y for x, y in zip(a, b)]
    assert len(a) == len(b) == 3, "the closed-form t quantile below holds for 2 degrees of freedom only"
    q = 0.975
    t = (2 * q - 1) * (2 / (4 * q * (1 - q))) ** 0.5  # Student t quantile with 2 degrees of freedom
    return _mean(d) + side * t * _std(d) / len(d) ** 0.5


def t_ci95_low(a, b):
    return _t_ci95(a, b, -1)


def t_ci95_high(a, b):
    return _t_ci95(a, b, 1)


def _tost(pair):
    """Equivalence of paired a and b within +/- the margin: the larger of the two one-sided paired t-test p-values."""
    a, b = pair
    m = _TIE_MARGIN_DB
    d = _mean([x - y for x, y in zip(a, b)])
    lower = paired_t_p(a, [y - m for y in b]) / 2  # H0: mean difference <= -margin
    if d <= -m:
        lower = 1 - lower
    upper = paired_t_p(a, [y + m for y in b]) / 2  # H0: mean difference >= +margin
    if d >= m:
        upper = 1 - upper
    return max(lower, upper)


# Per-seed arm pairs (a, b), seed order ---------------------------------------------------------------------------------

def _at(a, b, sigma, scenes=1600):
    return _psnrs(a, sigma, scenes), _psnrs(b, sigma, scenes)


def _at_s(a, b, sigma, scenes=1600):
    return _ssims(a, sigma, scenes), _ssims(b, sigma, scenes)


def _cls(learned, classical, sigma):
    """Learned PSNR per seed, and the single score of a classical method repeated once per seed (one-sample test)."""
    xs = _psnrs(learned, sigma, 1600)
    return xs, [_only(_psnrs(classical, sigma, 0))] * len(xs)


def _cls_s(learned, classical, sigma):
    xs = _ssims(learned, sigma, 1600)
    return xs, [_only(_ssims(classical, sigma, 0))] * len(xs)


def _gapn(a, lo, hi):
    """Per-seed gap (a minus blind spot) at the lower and at the higher noise level."""
    return _paired(a, "n2s", lo), _paired(a, "n2s", hi)


def _gapn_s(lo, hi):
    def gap(s):
        return [x - y for x, y in zip(_ssims("n2c", s, 1600), _ssims("n2s", s, 1600))]
    return gap(lo), gap(hi)


def _scn(method, lo, hi):
    return _psnrs(method, 25, lo), _psnrs(method, 25, hi)


def _scn_s(method, lo, hi):
    return _ssims(method, 25, lo), _ssims(method, 25, hi)


def _deficit(hi):
    """Per-seed n2n minus n2c at 100 scenes and at `hi` scenes, sigma 25."""
    return _paired("n2n", "n2c", 25, 100), _paired("n2n", "n2c", 25, hi)


def _bud(a, b, shots):
    return _psnrs_budget(a, shots), _psnrs_budget(b, shots)


def _bud_s(a, b, shots):
    return _ssims_budget(a, shots), _ssims_budget(b, shots)


def _ends(method):
    return _psnrs_budget(method, 1700), _psnrs_budget(method, 13600)


def _few(scenes, method, shots):
    """Noise2Noise at a small scene count against a method at a shot budget, sigma 25."""
    return _psnrs("n2n", 25, scenes), _psnrs_budget(method, shots)


def _slopes(method, counts):
    """Per seed: least-squares slope (dB per doubling) of PSNR on log2(scenes) at sigma 25; with zeros to test it."""
    import math
    xs = [math.log2(n) for n in counts]
    xbar = _mean(xs)
    sxx = sum((x - xbar) ** 2 for x in xs)
    ys_by_seed = zip(*(_psnrs(method, 25, n) for n in counts))
    out = [sum((x - xbar) * y for x, y in zip(xs, ys)) / sxx for ys in ys_by_seed]
    return out, [0.0] * len(out)


# 7.1 Noise levels, 1600 scenes: Noise2Noise against the clean target -----------------------------------------------------

@source("p_s15_n2n_n2c", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c PSNR, sigma 15, 1600 scenes")
def p_s15_n2n_n2c():
    return paired_t_p(*_at("n2n", "n2c", 15))


@source("cilo_s15_n2n_n2c", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2c, sigma 15, 1600 scenes")
def cilo_s15_n2n_n2c():
    return t_ci95_low(*_at("n2n", "n2c", 15))


@source("cihi_s15_n2n_n2c", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2c, sigma 15, 1600 scenes")
def cihi_s15_n2n_n2c():
    return t_ci95_high(*_at("n2n", "n2c", 15))


@source("ptost_s15_n2n_n2c", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs n2c PSNR, sigma 15, 1600 scenes")
def ptost_s15_n2n_n2c():
    return _tost(_at("n2n", "n2c", 15))


@source("p_s25_n2n_n2c", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c PSNR, sigma 25, 1600 scenes")
def p_s25_n2n_n2c():
    return paired_t_p(*_at("n2n", "n2c", 25))


@source("cilo_s25_n2n_n2c", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2c, sigma 25, 1600 scenes")
def cilo_s25_n2n_n2c():
    return t_ci95_low(*_at("n2n", "n2c", 25))


@source("cihi_s25_n2n_n2c", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2c, sigma 25, 1600 scenes")
def cihi_s25_n2n_n2c():
    return t_ci95_high(*_at("n2n", "n2c", 25))


@source("ptost_s25_n2n_n2c", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs n2c PSNR, sigma 25, 1600 scenes")
def ptost_s25_n2n_n2c():
    return _tost(_at("n2n", "n2c", 25))


@source("dz_s25_n2n_n2c", means="Cohen's dz of the per-seed PSNR differences n2n minus n2c, sigma 25, 1600 scenes (3 seeds)")
def dz_s25_n2n_n2c():
    return cohens_dz(*_at("n2n", "n2c", 25))


@source("p_s50_n2n_n2c", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c PSNR, sigma 50, 1600 scenes")
def p_s50_n2n_n2c():
    return paired_t_p(*_at("n2n", "n2c", 50))


@source("cilo_s50_n2n_n2c", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2c, sigma 50, 1600 scenes")
def cilo_s50_n2n_n2c():
    return t_ci95_low(*_at("n2n", "n2c", 50))


@source("cihi_s50_n2n_n2c", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2c, sigma 50, 1600 scenes")
def cihi_s50_n2n_n2c():
    return t_ci95_high(*_at("n2n", "n2c", 50))


@source("ptost_s50_n2n_n2c", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs n2c PSNR, sigma 50, 1600 scenes")
def ptost_s50_n2n_n2c():
    return _tost(_at("n2n", "n2c", 50))


@source("p_s15_n2n_n2c_ssim", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c SSIM, sigma 15, 1600 scenes")
def p_s15_n2n_n2c_ssim():
    return paired_t_p(*_at_s("n2n", "n2c", 15))


@source("p_s25_n2n_n2c_ssim", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c SSIM, sigma 25, 1600 scenes")
def p_s25_n2n_n2c_ssim():
    return paired_t_p(*_at_s("n2n", "n2c", 25))


@source("p_s50_n2n_n2c_ssim", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c SSIM, sigma 50, 1600 scenes")
def p_s50_n2n_n2c_ssim():
    return paired_t_p(*_at_s("n2n", "n2c", 50))


# 7.2 Noise levels, 1600 scenes: clean target and Noise2Noise against the blind spot --------------------------------------

@source("p_s15_n2c_n2s", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s PSNR, sigma 15, 1600 scenes")
def p_s15_n2c_n2s():
    return paired_t_p(*_at("n2c", "n2s", 15))


@source("cilo_s15_n2c_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) n2c minus n2s, sigma 15, 1600 scenes")
def cilo_s15_n2c_n2s():
    return t_ci95_low(*_at("n2c", "n2s", 15))


@source("cihi_s15_n2c_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) n2c minus n2s, sigma 15, 1600 scenes")
def cihi_s15_n2c_n2s():
    return t_ci95_high(*_at("n2c", "n2s", 15))


@source("p_s25_n2c_n2s", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s PSNR, sigma 25, 1600 scenes")
def p_s25_n2c_n2s():
    return paired_t_p(*_at("n2c", "n2s", 25))


@source("cilo_s25_n2c_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) n2c minus n2s, sigma 25, 1600 scenes")
def cilo_s25_n2c_n2s():
    return t_ci95_low(*_at("n2c", "n2s", 25))


@source("cihi_s25_n2c_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) n2c minus n2s, sigma 25, 1600 scenes")
def cihi_s25_n2c_n2s():
    return t_ci95_high(*_at("n2c", "n2s", 25))


@source("p_s50_n2c_n2s", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s PSNR, sigma 50, 1600 scenes")
def p_s50_n2c_n2s():
    return paired_t_p(*_at("n2c", "n2s", 50))


@source("cilo_s50_n2c_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) n2c minus n2s, sigma 50, 1600 scenes")
def cilo_s50_n2c_n2s():
    return t_ci95_low(*_at("n2c", "n2s", 50))


@source("cihi_s50_n2c_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) n2c minus n2s, sigma 50, 1600 scenes")
def cihi_s50_n2c_n2s():
    return t_ci95_high(*_at("n2c", "n2s", 50))


@source("p_s15_n2n_n2s", means="p-value, paired t-test over 3 seeds (same scenes, shot-0 noise, init): n2n vs n2s PSNR, sigma 15, 1600 scenes")
def p_s15_n2n_n2s():
    return paired_t_p(*_at("n2n", "n2s", 15))


@source("cilo_s15_n2n_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, sigma 15, 1600 scenes")
def cilo_s15_n2n_n2s():
    return t_ci95_low(*_at("n2n", "n2s", 15))


@source("cihi_s15_n2n_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, sigma 15, 1600 scenes")
def cihi_s15_n2n_n2s():
    return t_ci95_high(*_at("n2n", "n2s", 15))


@source("dz_s15_n2n_n2s", means="Cohen's dz of the per-seed PSNR differences n2n minus n2s, sigma 15, 1600 scenes (3 seeds)")
def dz_s15_n2n_n2s():
    return cohens_dz(*_at("n2n", "n2s", 15))


@source("p_s25_n2n_n2s", means="p-value, paired t-test over 3 seeds (same scenes, shot-0 noise, init): n2n vs n2s PSNR, sigma 25, 1600 scenes")
def p_s25_n2n_n2s():
    return paired_t_p(*_at("n2n", "n2s", 25))


@source("cilo_s25_n2n_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, sigma 25, 1600 scenes")
def cilo_s25_n2n_n2s():
    return t_ci95_low(*_at("n2n", "n2s", 25))


@source("cihi_s25_n2n_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, sigma 25, 1600 scenes")
def cihi_s25_n2n_n2s():
    return t_ci95_high(*_at("n2n", "n2s", 25))


@source("dz_s25_n2n_n2s", means="Cohen's dz of the per-seed PSNR differences n2n minus n2s, sigma 25, 1600 scenes (3 seeds)")
def dz_s25_n2n_n2s():
    return cohens_dz(*_at("n2n", "n2s", 25))


@source("p_s50_n2n_n2s", means="p-value, paired t-test over 3 seeds (same scenes, shot-0 noise, init): n2n vs n2s PSNR, sigma 50, 1600 scenes")
def p_s50_n2n_n2s():
    return paired_t_p(*_at("n2n", "n2s", 50))


@source("cilo_s50_n2n_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, sigma 50, 1600 scenes")
def cilo_s50_n2n_n2s():
    return t_ci95_low(*_at("n2n", "n2s", 50))


@source("cihi_s50_n2n_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, sigma 50, 1600 scenes")
def cihi_s50_n2n_n2s():
    return t_ci95_high(*_at("n2n", "n2s", 50))


@source("dz_s50_n2n_n2s", means="Cohen's dz of the per-seed PSNR differences n2n minus n2s, sigma 50, 1600 scenes (3 seeds)")
def dz_s50_n2n_n2s():
    return cohens_dz(*_at("n2n", "n2s", 50))


@source("p_s15_n2c_n2s_ssim", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s SSIM, sigma 15, 1600 scenes")
def p_s15_n2c_n2s_ssim():
    return paired_t_p(*_at_s("n2c", "n2s", 15))


@source("p_s25_n2c_n2s_ssim", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s SSIM, sigma 25, 1600 scenes")
def p_s25_n2c_n2s_ssim():
    return paired_t_p(*_at_s("n2c", "n2s", 25))


@source("p_s50_n2c_n2s_ssim", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s SSIM, sigma 50, 1600 scenes")
def p_s50_n2c_n2s_ssim():
    return paired_t_p(*_at_s("n2c", "n2s", 50))


# 7.3 Learned against classical (one run, deterministic), 1600 scenes ------------------------------------------------------

@source("p_s15_n2c_nlm", means="p-value, one-sample t-test, 3 seeds of n2c vs the single non-local means score, PSNR, sigma 15, 1600 scenes")
def p_s15_n2c_nlm():
    return paired_t_p(*_cls("n2c", "nlm", 15))


@source("cilo_s15_n2c_nlm", means="95% t-interval, low end over 3 seeds: PSNR (dB) n2c minus non-local means (single score), sigma 15, 1600 scenes")
def cilo_s15_n2c_nlm():
    return t_ci95_low(*_cls("n2c", "nlm", 15))


@source("cihi_s15_n2c_nlm", means="95% t-interval, high end over 3 seeds: PSNR (dB) n2c minus non-local means (single score), sigma 15, 1600 scenes")
def cihi_s15_n2c_nlm():
    return t_ci95_high(*_cls("n2c", "nlm", 15))


@source("p_s25_n2c_nlm", means="p-value, one-sample t-test, 3 seeds of n2c vs the single non-local means score, PSNR, sigma 25, 1600 scenes")
def p_s25_n2c_nlm():
    return paired_t_p(*_cls("n2c", "nlm", 25))


@source("cilo_s25_n2c_nlm", means="95% t-interval, low end over 3 seeds: PSNR (dB) n2c minus non-local means (single score), sigma 25, 1600 scenes")
def cilo_s25_n2c_nlm():
    return t_ci95_low(*_cls("n2c", "nlm", 25))


@source("cihi_s25_n2c_nlm", means="95% t-interval, high end over 3 seeds: PSNR (dB) n2c minus non-local means (single score), sigma 25, 1600 scenes")
def cihi_s25_n2c_nlm():
    return t_ci95_high(*_cls("n2c", "nlm", 25))


@source("p_s50_n2c_nlm", means="p-value, one-sample t-test, 3 seeds of n2c vs the single non-local means score, PSNR, sigma 50, 1600 scenes")
def p_s50_n2c_nlm():
    return paired_t_p(*_cls("n2c", "nlm", 50))


@source("cilo_s50_n2c_nlm", means="95% t-interval, low end over 3 seeds: PSNR (dB) n2c minus non-local means (single score), sigma 50, 1600 scenes")
def cilo_s50_n2c_nlm():
    return t_ci95_low(*_cls("n2c", "nlm", 50))


@source("cihi_s50_n2c_nlm", means="95% t-interval, high end over 3 seeds: PSNR (dB) n2c minus non-local means (single score), sigma 50, 1600 scenes")
def cihi_s50_n2c_nlm():
    return t_ci95_high(*_cls("n2c", "nlm", 50))


@source("p_s15_n2n_nlm", means="p-value, one-sample t-test, 3 seeds of n2n vs the single non-local means score, PSNR, sigma 15, 1600 scenes")
def p_s15_n2n_nlm():
    return paired_t_p(*_cls("n2n", "nlm", 15))


@source("cilo_s15_n2n_nlm", means="95% t-interval, low end over 3 seeds: PSNR (dB) n2n minus non-local means (single score), sigma 15, 1600 scenes")
def cilo_s15_n2n_nlm():
    return t_ci95_low(*_cls("n2n", "nlm", 15))


@source("cihi_s15_n2n_nlm", means="95% t-interval, high end over 3 seeds: PSNR (dB) n2n minus non-local means (single score), sigma 15, 1600 scenes")
def cihi_s15_n2n_nlm():
    return t_ci95_high(*_cls("n2n", "nlm", 15))


@source("p_s25_n2n_nlm", means="p-value, one-sample t-test, 3 seeds of n2n vs the single non-local means score, PSNR, sigma 25, 1600 scenes")
def p_s25_n2n_nlm():
    return paired_t_p(*_cls("n2n", "nlm", 25))


@source("cilo_s25_n2n_nlm", means="95% t-interval, low end over 3 seeds: PSNR (dB) n2n minus non-local means (single score), sigma 25, 1600 scenes")
def cilo_s25_n2n_nlm():
    return t_ci95_low(*_cls("n2n", "nlm", 25))


@source("cihi_s25_n2n_nlm", means="95% t-interval, high end over 3 seeds: PSNR (dB) n2n minus non-local means (single score), sigma 25, 1600 scenes")
def cihi_s25_n2n_nlm():
    return t_ci95_high(*_cls("n2n", "nlm", 25))


@source("p_s50_n2n_nlm", means="p-value, one-sample t-test, 3 seeds of n2n vs the single non-local means score, PSNR, sigma 50, 1600 scenes")
def p_s50_n2n_nlm():
    return paired_t_p(*_cls("n2n", "nlm", 50))


@source("cilo_s50_n2n_nlm", means="95% t-interval, low end over 3 seeds: PSNR (dB) n2n minus non-local means (single score), sigma 50, 1600 scenes")
def cilo_s50_n2n_nlm():
    return t_ci95_low(*_cls("n2n", "nlm", 50))


@source("cihi_s50_n2n_nlm", means="95% t-interval, high end over 3 seeds: PSNR (dB) n2n minus non-local means (single score), sigma 50, 1600 scenes")
def cihi_s50_n2n_nlm():
    return t_ci95_high(*_cls("n2n", "nlm", 50))


@source("p_s15_n2s_nlm", means="p-value, one-sample t-test, 3 seeds of n2s vs the single non-local means score, PSNR, sigma 15, 1600 scenes")
def p_s15_n2s_nlm():
    return paired_t_p(*_cls("n2s", "nlm", 15))


@source("cilo_s15_n2s_nlm", means="95% t-interval, low end over 3 seeds: PSNR (dB) n2s minus non-local means (single score), sigma 15, 1600 scenes")
def cilo_s15_n2s_nlm():
    return t_ci95_low(*_cls("n2s", "nlm", 15))


@source("cihi_s15_n2s_nlm", means="95% t-interval, high end over 3 seeds: PSNR (dB) n2s minus non-local means (single score), sigma 15, 1600 scenes")
def cihi_s15_n2s_nlm():
    return t_ci95_high(*_cls("n2s", "nlm", 15))


@source("p_s25_n2s_nlm", means="p-value, one-sample t-test, 3 seeds of n2s vs the single non-local means score, PSNR, sigma 25, 1600 scenes")
def p_s25_n2s_nlm():
    return paired_t_p(*_cls("n2s", "nlm", 25))


@source("cilo_s25_n2s_nlm", means="95% t-interval, low end over 3 seeds: PSNR (dB) n2s minus non-local means (single score), sigma 25, 1600 scenes")
def cilo_s25_n2s_nlm():
    return t_ci95_low(*_cls("n2s", "nlm", 25))


@source("cihi_s25_n2s_nlm", means="95% t-interval, high end over 3 seeds: PSNR (dB) n2s minus non-local means (single score), sigma 25, 1600 scenes")
def cihi_s25_n2s_nlm():
    return t_ci95_high(*_cls("n2s", "nlm", 25))


@source("p_s50_n2s_nlm", means="p-value, one-sample t-test, 3 seeds of n2s vs the single non-local means score, PSNR, sigma 50, 1600 scenes")
def p_s50_n2s_nlm():
    return paired_t_p(*_cls("n2s", "nlm", 50))


@source("cilo_s50_n2s_nlm", means="95% t-interval, low end over 3 seeds: PSNR (dB) n2s minus non-local means (single score), sigma 50, 1600 scenes")
def cilo_s50_n2s_nlm():
    return t_ci95_low(*_cls("n2s", "nlm", 50))


@source("cihi_s50_n2s_nlm", means="95% t-interval, high end over 3 seeds: PSNR (dB) n2s minus non-local means (single score), sigma 50, 1600 scenes")
def cihi_s50_n2s_nlm():
    return t_ci95_high(*_cls("n2s", "nlm", 50))


@source("p_s15_n2c_wav", means="p-value, one-sample t-test, 3 seeds of n2c vs the single wavelet score, PSNR, sigma 15, 1600 scenes")
def p_s15_n2c_wav():
    return paired_t_p(*_cls("n2c", "wavelet", 15))


@source("p_s25_n2c_wav", means="p-value, one-sample t-test, 3 seeds of n2c vs the single wavelet score, PSNR, sigma 25, 1600 scenes")
def p_s25_n2c_wav():
    return paired_t_p(*_cls("n2c", "wavelet", 25))


@source("p_s50_n2c_wav", means="p-value, one-sample t-test, 3 seeds of n2c vs the single wavelet score, PSNR, sigma 50, 1600 scenes")
def p_s50_n2c_wav():
    return paired_t_p(*_cls("n2c", "wavelet", 50))


@source("p_s15_n2n_wav", means="p-value, one-sample t-test, 3 seeds of n2n vs the single wavelet score, PSNR, sigma 15, 1600 scenes")
def p_s15_n2n_wav():
    return paired_t_p(*_cls("n2n", "wavelet", 15))


@source("p_s25_n2n_wav", means="p-value, one-sample t-test, 3 seeds of n2n vs the single wavelet score, PSNR, sigma 25, 1600 scenes")
def p_s25_n2n_wav():
    return paired_t_p(*_cls("n2n", "wavelet", 25))


@source("p_s50_n2n_wav", means="p-value, one-sample t-test, 3 seeds of n2n vs the single wavelet score, PSNR, sigma 50, 1600 scenes")
def p_s50_n2n_wav():
    return paired_t_p(*_cls("n2n", "wavelet", 50))


@source("p_s15_n2s_wav", means="p-value, one-sample t-test, 3 seeds of n2s vs the single wavelet score, PSNR, sigma 15, 1600 scenes")
def p_s15_n2s_wav():
    return paired_t_p(*_cls("n2s", "wavelet", 15))


@source("p_s25_n2s_wav", means="p-value, one-sample t-test, 3 seeds of n2s vs the single wavelet score, PSNR, sigma 25, 1600 scenes")
def p_s25_n2s_wav():
    return paired_t_p(*_cls("n2s", "wavelet", 25))


@source("p_s50_n2s_wav", means="p-value, one-sample t-test, 3 seeds of n2s vs the single wavelet score, PSNR, sigma 50, 1600 scenes")
def p_s50_n2s_wav():
    return paired_t_p(*_cls("n2s", "wavelet", 50))


@source("p_s15_n2c_nlm_ssim", means="p-value, one-sample t-test, 3 seeds of n2c vs the single non-local means score, SSIM, sigma 15, 1600 scenes")
def p_s15_n2c_nlm_ssim():
    return paired_t_p(*_cls_s("n2c", "nlm", 15))


@source("p_s25_n2c_nlm_ssim", means="p-value, one-sample t-test, 3 seeds of n2c vs the single non-local means score, SSIM, sigma 25, 1600 scenes")
def p_s25_n2c_nlm_ssim():
    return paired_t_p(*_cls_s("n2c", "nlm", 25))


@source("p_s50_n2c_nlm_ssim", means="p-value, one-sample t-test, 3 seeds of n2c vs the single non-local means score, SSIM, sigma 50, 1600 scenes")
def p_s50_n2c_nlm_ssim():
    return paired_t_p(*_cls_s("n2c", "nlm", 50))


@source("p_s15_n2n_nlm_ssim", means="p-value, one-sample t-test, 3 seeds of n2n vs the single non-local means score, SSIM, sigma 15, 1600 scenes")
def p_s15_n2n_nlm_ssim():
    return paired_t_p(*_cls_s("n2n", "nlm", 15))


@source("p_s25_n2n_nlm_ssim", means="p-value, one-sample t-test, 3 seeds of n2n vs the single non-local means score, SSIM, sigma 25, 1600 scenes")
def p_s25_n2n_nlm_ssim():
    return paired_t_p(*_cls_s("n2n", "nlm", 25))


@source("p_s50_n2n_nlm_ssim", means="p-value, one-sample t-test, 3 seeds of n2n vs the single non-local means score, SSIM, sigma 50, 1600 scenes")
def p_s50_n2n_nlm_ssim():
    return paired_t_p(*_cls_s("n2n", "nlm", 50))


@source("p_s15_n2s_nlm_ssim", means="p-value, one-sample t-test, 3 seeds of n2s vs the single non-local means score, SSIM, sigma 15, 1600 scenes")
def p_s15_n2s_nlm_ssim():
    return paired_t_p(*_cls_s("n2s", "nlm", 15))


@source("p_s25_n2s_nlm_ssim", means="p-value, one-sample t-test, 3 seeds of n2s vs the single non-local means score, SSIM, sigma 25, 1600 scenes")
def p_s25_n2s_nlm_ssim():
    return paired_t_p(*_cls_s("n2s", "nlm", 25))


@source("cilo_s25_n2s_nlm_ssim", means="95% t-interval, low end over 3 seeds: SSIM n2s minus non-local means (single score), sigma 25, 1600 scenes")
def cilo_s25_n2s_nlm_ssim():
    return t_ci95_low(*_cls_s("n2s", "nlm", 25))


@source("cihi_s25_n2s_nlm_ssim", means="95% t-interval, high end over 3 seeds: SSIM n2s minus non-local means (single score), sigma 25, 1600 scenes")
def cihi_s25_n2s_nlm_ssim():
    return t_ci95_high(*_cls_s("n2s", "nlm", 25))


@source("p_s50_n2s_nlm_ssim", means="p-value, one-sample t-test, 3 seeds of n2s vs the single non-local means score, SSIM, sigma 50, 1600 scenes")
def p_s50_n2s_nlm_ssim():
    return paired_t_p(*_cls_s("n2s", "nlm", 50))


@source("p_s15_n2s_wav_ssim", means="p-value, one-sample t-test, 3 seeds of n2s vs the single wavelet score, SSIM, sigma 15, 1600 scenes")
def p_s15_n2s_wav_ssim():
    return paired_t_p(*_cls_s("n2s", "wavelet", 15))


@source("p_s25_n2s_wav_ssim", means="p-value, one-sample t-test, 3 seeds of n2s vs the single wavelet score, SSIM, sigma 25, 1600 scenes")
def p_s25_n2s_wav_ssim():
    return paired_t_p(*_cls_s("n2s", "wavelet", 25))


@source("p_s50_n2s_wav_ssim", means="p-value, one-sample t-test, 3 seeds of n2s vs the single wavelet score, SSIM, sigma 50, 1600 scenes")
def p_s50_n2s_wav_ssim():
    return paired_t_p(*_cls_s("n2s", "wavelet", 50))


# 7.4 Does the blind-spot gap grow as noise falls? a = gap at the lower noise level ---------------------------------------

@source("p_gap_s15_s50", means="p-value, paired t-test over 3 seeds (same scenes, unit noise, init across sigma): n2c-minus-n2s PSNR gap at sigma 15 vs sigma 50, 1600 scenes")
def p_gap_s15_s50():
    return paired_t_p(*_gapn("n2c", 15, 50))


@source("cilo_gap_s15_s50", means="95% t-interval, low end, paired by seed: n2c-minus-n2s PSNR gap (dB) at sigma 15 minus at sigma 50")
def cilo_gap_s15_s50():
    return t_ci95_low(*_gapn("n2c", 15, 50))


@source("cihi_gap_s15_s50", means="95% t-interval, high end, paired by seed: n2c-minus-n2s PSNR gap (dB) at sigma 15 minus at sigma 50")
def cihi_gap_s15_s50():
    return t_ci95_high(*_gapn("n2c", 15, 50))


@source("dz_gap_s15_s50", means="Cohen's dz of the per-seed change in the n2c-minus-n2s PSNR gap, sigma 15 minus sigma 50 (3 seeds)")
def dz_gap_s15_s50():
    return cohens_dz(*_gapn("n2c", 15, 50))


@source("p_gap_s15_s25", means="p-value, paired t-test over 3 seeds (same scenes, unit noise, init across sigma): n2c-minus-n2s PSNR gap at sigma 15 vs sigma 25, 1600 scenes")
def p_gap_s15_s25():
    return paired_t_p(*_gapn("n2c", 15, 25))


@source("p_gap_s25_s50", means="p-value, paired t-test over 3 seeds (same scenes, unit noise, init across sigma): n2c-minus-n2s PSNR gap at sigma 25 vs sigma 50, 1600 scenes")
def p_gap_s25_s50():
    return paired_t_p(*_gapn("n2c", 25, 50))


@source("p_gapn2n_s15_s50", means="p-value, paired t-test over 3 seeds (same scenes, unit noise, init across sigma): n2n-minus-n2s PSNR gap at sigma 15 vs sigma 50, 1600 scenes")
def p_gapn2n_s15_s50():
    return paired_t_p(*_gapn("n2n", 15, 50))


@source("p_gapn2n_s15_s25", means="p-value, paired t-test over 3 seeds (same scenes, unit noise, init across sigma): n2n-minus-n2s PSNR gap at sigma 15 vs sigma 25, 1600 scenes")
def p_gapn2n_s15_s25():
    return paired_t_p(*_gapn("n2n", 15, 25))


@source("p_gapn2n_s25_s50", means="p-value, paired t-test over 3 seeds (same scenes, unit noise, init across sigma): n2n-minus-n2s PSNR gap at sigma 25 vs sigma 50, 1600 scenes")
def p_gapn2n_s25_s50():
    return paired_t_p(*_gapn("n2n", 25, 50))


@source("p_gap_s15_s50_ssim", means="p-value, paired t-test over 3 seeds (paired across sigma): n2c-minus-n2s SSIM gap at sigma 15 vs sigma 50, 1600 scenes")
def p_gap_s15_s50_ssim():
    return paired_t_p(*_gapn_s(15, 50))


@source("p_gap_s15_s25_ssim", means="p-value, paired t-test over 3 seeds (paired across sigma): n2c-minus-n2s SSIM gap at sigma 15 vs sigma 25, 1600 scenes")
def p_gap_s15_s25_ssim():
    return paired_t_p(*_gapn_s(15, 25))


@source("p_gap_s25_s50_ssim", means="p-value, paired t-test over 3 seeds (paired across sigma): n2c-minus-n2s SSIM gap at sigma 25 vs sigma 50, 1600 scenes")
def p_gap_s25_s50_ssim():
    return paired_t_p(*_gapn_s(25, 50))


# 7.5 Methods at the other scene counts, sigma 25 ---------------------------------------------------------------------------

@source("p_sc100_n2n_n2c", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c PSNR, sigma 25, 100 scenes")
def p_sc100_n2n_n2c():
    return paired_t_p(*_at("n2n", "n2c", 25, 100))


@source("cilo_sc100_n2n_n2c", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2c, sigma 25, 100 scenes")
def cilo_sc100_n2n_n2c():
    return t_ci95_low(*_at("n2n", "n2c", 25, 100))


@source("cihi_sc100_n2n_n2c", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2c, sigma 25, 100 scenes")
def cihi_sc100_n2n_n2c():
    return t_ci95_high(*_at("n2n", "n2c", 25, 100))


@source("ptost_sc100_n2n_n2c", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs n2c PSNR, sigma 25, 100 scenes")
def ptost_sc100_n2n_n2c():
    return _tost(_at("n2n", "n2c", 25, 100))


@source("p_sc400_n2n_n2c", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c PSNR, sigma 25, 400 scenes")
def p_sc400_n2n_n2c():
    return paired_t_p(*_at("n2n", "n2c", 25, 400))


@source("cilo_sc400_n2n_n2c", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2c, sigma 25, 400 scenes")
def cilo_sc400_n2n_n2c():
    return t_ci95_low(*_at("n2n", "n2c", 25, 400))


@source("cihi_sc400_n2n_n2c", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2c, sigma 25, 400 scenes")
def cihi_sc400_n2n_n2c():
    return t_ci95_high(*_at("n2n", "n2c", 25, 400))


@source("ptost_sc400_n2n_n2c", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs n2c PSNR, sigma 25, 400 scenes")
def ptost_sc400_n2n_n2c():
    return _tost(_at("n2n", "n2c", 25, 400))


@source("p_sc6400_n2n_n2c", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2n vs n2c PSNR, sigma 25, 6400 scenes")
def p_sc6400_n2n_n2c():
    return paired_t_p(*_at("n2n", "n2c", 25, 6400))


@source("cilo_sc6400_n2n_n2c", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2c, sigma 25, 6400 scenes")
def cilo_sc6400_n2n_n2c():
    return t_ci95_low(*_at("n2n", "n2c", 25, 6400))


@source("cihi_sc6400_n2n_n2c", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2c, sigma 25, 6400 scenes")
def cihi_sc6400_n2n_n2c():
    return t_ci95_high(*_at("n2n", "n2c", 25, 6400))


@source("ptost_sc6400_n2n_n2c", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs n2c PSNR, sigma 25, 6400 scenes")
def ptost_sc6400_n2n_n2c():
    return _tost(_at("n2n", "n2c", 25, 6400))


@source("p_sc100_n2c_n2s", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s PSNR, sigma 25, 100 scenes")
def p_sc100_n2c_n2s():
    return paired_t_p(*_at("n2c", "n2s", 25, 100))


@source("cilo_sc100_n2c_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) n2c minus n2s, sigma 25, 100 scenes")
def cilo_sc100_n2c_n2s():
    return t_ci95_low(*_at("n2c", "n2s", 25, 100))


@source("cihi_sc100_n2c_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) n2c minus n2s, sigma 25, 100 scenes")
def cihi_sc100_n2c_n2s():
    return t_ci95_high(*_at("n2c", "n2s", 25, 100))


@source("p_sc400_n2c_n2s", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s PSNR, sigma 25, 400 scenes")
def p_sc400_n2c_n2s():
    return paired_t_p(*_at("n2c", "n2s", 25, 400))


@source("cilo_sc400_n2c_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) n2c minus n2s, sigma 25, 400 scenes")
def cilo_sc400_n2c_n2s():
    return t_ci95_low(*_at("n2c", "n2s", 25, 400))


@source("cihi_sc400_n2c_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) n2c minus n2s, sigma 25, 400 scenes")
def cihi_sc400_n2c_n2s():
    return t_ci95_high(*_at("n2c", "n2s", 25, 400))


@source("p_sc6400_n2c_n2s", means="p-value, paired t-test over 3 seeds (same scenes, noise, init): n2c vs n2s PSNR, sigma 25, 6400 scenes")
def p_sc6400_n2c_n2s():
    return paired_t_p(*_at("n2c", "n2s", 25, 6400))


@source("cilo_sc6400_n2c_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) n2c minus n2s, sigma 25, 6400 scenes")
def cilo_sc6400_n2c_n2s():
    return t_ci95_low(*_at("n2c", "n2s", 25, 6400))


@source("cihi_sc6400_n2c_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) n2c minus n2s, sigma 25, 6400 scenes")
def cihi_sc6400_n2c_n2s():
    return t_ci95_high(*_at("n2c", "n2s", 25, 6400))


@source("p_sc100_n2n_n2s", means="p-value, paired t-test over 3 seeds (same scenes, shot-0 noise, init): n2n vs n2s PSNR, sigma 25, 100 scenes")
def p_sc100_n2n_n2s():
    return paired_t_p(*_at("n2n", "n2s", 25, 100))


@source("cilo_sc100_n2n_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, sigma 25, 100 scenes")
def cilo_sc100_n2n_n2s():
    return t_ci95_low(*_at("n2n", "n2s", 25, 100))


@source("cihi_sc100_n2n_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, sigma 25, 100 scenes")
def cihi_sc100_n2n_n2s():
    return t_ci95_high(*_at("n2n", "n2s", 25, 100))


@source("p_sc400_n2n_n2s", means="p-value, paired t-test over 3 seeds (same scenes, shot-0 noise, init): n2n vs n2s PSNR, sigma 25, 400 scenes")
def p_sc400_n2n_n2s():
    return paired_t_p(*_at("n2n", "n2s", 25, 400))


@source("cilo_sc400_n2n_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, sigma 25, 400 scenes")
def cilo_sc400_n2n_n2s():
    return t_ci95_low(*_at("n2n", "n2s", 25, 400))


@source("cihi_sc400_n2n_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, sigma 25, 400 scenes")
def cihi_sc400_n2n_n2s():
    return t_ci95_high(*_at("n2n", "n2s", 25, 400))


@source("p_sc6400_n2n_n2s", means="p-value, paired t-test over 3 seeds (same scenes, shot-0 noise, init): n2n vs n2s PSNR, sigma 25, 6400 scenes")
def p_sc6400_n2n_n2s():
    return paired_t_p(*_at("n2n", "n2s", 25, 6400))


@source("cilo_sc6400_n2n_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, sigma 25, 6400 scenes")
def cilo_sc6400_n2n_n2s():
    return t_ci95_low(*_at("n2n", "n2s", 25, 6400))


@source("cihi_sc6400_n2n_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, sigma 25, 6400 scenes")
def cihi_sc6400_n2n_n2s():
    return t_ci95_high(*_at("n2n", "n2s", 25, 6400))


@source("p_deficit_sc100_sc400", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n-minus-n2c PSNR at 100 scenes vs at 400 scenes, sigma 25")
def p_deficit_sc100_sc400():
    return paired_t_p(*_deficit(400))


@source("p_deficit_sc100_sc6400", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n-minus-n2c PSNR at 100 scenes vs at 6400 scenes, sigma 25")
def p_deficit_sc100_sc6400():
    return paired_t_p(*_deficit(6400))


# 7.6 Does one method gain from more scenes? sigma 25; a = fewer scenes ----------------------------------------------------

@source("p_n2c_sc100_sc400", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2c PSNR, 100 vs 400 scenes, sigma 25")
def p_n2c_sc100_sc400():
    return paired_t_p(*_scn("n2c", 100, 400))


@source("cilo_n2c_sc100_sc400", means="95% t-interval, low end, paired by seed: n2c PSNR (dB) at 100 minus at 400 scenes, sigma 25")
def cilo_n2c_sc100_sc400():
    return t_ci95_low(*_scn("n2c", 100, 400))


@source("cihi_n2c_sc100_sc400", means="95% t-interval, high end, paired by seed: n2c PSNR (dB) at 100 minus at 400 scenes, sigma 25")
def cihi_n2c_sc100_sc400():
    return t_ci95_high(*_scn("n2c", 100, 400))


@source("ptost_n2c_sc100_sc400", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2c PSNR, 100 vs 400 scenes, sigma 25")
def ptost_n2c_sc100_sc400():
    return _tost(_scn("n2c", 100, 400))


@source("p_n2c_sc100_sc1600", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2c PSNR, 100 vs 1600 scenes, sigma 25")
def p_n2c_sc100_sc1600():
    return paired_t_p(*_scn("n2c", 100, 1600))


@source("p_n2c_sc100_sc6400", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2c PSNR, 100 vs 6400 scenes, sigma 25")
def p_n2c_sc100_sc6400():
    return paired_t_p(*_scn("n2c", 100, 6400))


@source("cilo_n2c_sc100_sc6400", means="95% t-interval, low end, paired by seed: n2c PSNR (dB) at 100 minus at 6400 scenes, sigma 25")
def cilo_n2c_sc100_sc6400():
    return t_ci95_low(*_scn("n2c", 100, 6400))


@source("cihi_n2c_sc100_sc6400", means="95% t-interval, high end, paired by seed: n2c PSNR (dB) at 100 minus at 6400 scenes, sigma 25")
def cihi_n2c_sc100_sc6400():
    return t_ci95_high(*_scn("n2c", 100, 6400))


@source("ptost_n2c_sc100_sc6400", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2c PSNR, 100 vs 6400 scenes, sigma 25")
def ptost_n2c_sc100_sc6400():
    return _tost(_scn("n2c", 100, 6400))


@source("p_n2c_sc400_sc1600", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2c PSNR, 400 vs 1600 scenes, sigma 25")
def p_n2c_sc400_sc1600():
    return paired_t_p(*_scn("n2c", 400, 1600))


@source("p_n2c_sc400_sc6400", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2c PSNR, 400 vs 6400 scenes, sigma 25")
def p_n2c_sc400_sc6400():
    return paired_t_p(*_scn("n2c", 400, 6400))


@source("p_n2c_sc1600_sc6400", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2c PSNR, 1600 vs 6400 scenes, sigma 25")
def p_n2c_sc1600_sc6400():
    return paired_t_p(*_scn("n2c", 1600, 6400))


@source("p_n2n_sc100_sc400", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n PSNR, 100 vs 400 scenes, sigma 25")
def p_n2n_sc100_sc400():
    return paired_t_p(*_scn("n2n", 100, 400))


@source("cilo_n2n_sc100_sc400", means="95% t-interval, low end, paired by seed: n2n PSNR (dB) at 100 minus at 400 scenes, sigma 25")
def cilo_n2n_sc100_sc400():
    return t_ci95_low(*_scn("n2n", 100, 400))


@source("cihi_n2n_sc100_sc400", means="95% t-interval, high end, paired by seed: n2n PSNR (dB) at 100 minus at 400 scenes, sigma 25")
def cihi_n2n_sc100_sc400():
    return t_ci95_high(*_scn("n2n", 100, 400))


@source("ptost_n2n_sc100_sc400", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n PSNR, 100 vs 400 scenes, sigma 25")
def ptost_n2n_sc100_sc400():
    return _tost(_scn("n2n", 100, 400))


@source("dz_n2n_sc100_sc400", means="Cohen's dz of the per-seed n2n PSNR differences, 100 minus 400 scenes, sigma 25 (3 seeds)")
def dz_n2n_sc100_sc400():
    return cohens_dz(*_scn("n2n", 100, 400))


@source("p_n2n_sc100_sc1600", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n PSNR, 100 vs 1600 scenes, sigma 25")
def p_n2n_sc100_sc1600():
    return paired_t_p(*_scn("n2n", 100, 1600))


@source("cilo_n2n_sc100_sc1600", means="95% t-interval, low end, paired by seed: n2n PSNR (dB) at 100 minus at 1600 scenes, sigma 25")
def cilo_n2n_sc100_sc1600():
    return t_ci95_low(*_scn("n2n", 100, 1600))


@source("cihi_n2n_sc100_sc1600", means="95% t-interval, high end, paired by seed: n2n PSNR (dB) at 100 minus at 1600 scenes, sigma 25")
def cihi_n2n_sc100_sc1600():
    return t_ci95_high(*_scn("n2n", 100, 1600))


@source("p_n2n_sc100_sc6400", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n PSNR, 100 vs 6400 scenes, sigma 25")
def p_n2n_sc100_sc6400():
    return paired_t_p(*_scn("n2n", 100, 6400))


@source("cilo_n2n_sc100_sc6400", means="95% t-interval, low end, paired by seed: n2n PSNR (dB) at 100 minus at 6400 scenes, sigma 25")
def cilo_n2n_sc100_sc6400():
    return t_ci95_low(*_scn("n2n", 100, 6400))


@source("cihi_n2n_sc100_sc6400", means="95% t-interval, high end, paired by seed: n2n PSNR (dB) at 100 minus at 6400 scenes, sigma 25")
def cihi_n2n_sc100_sc6400():
    return t_ci95_high(*_scn("n2n", 100, 6400))


@source("ptost_n2n_sc100_sc6400", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n PSNR, 100 vs 6400 scenes, sigma 25")
def ptost_n2n_sc100_sc6400():
    return _tost(_scn("n2n", 100, 6400))


@source("dz_n2n_sc100_sc6400", means="Cohen's dz of the per-seed n2n PSNR differences, 100 minus 6400 scenes, sigma 25 (3 seeds)")
def dz_n2n_sc100_sc6400():
    return cohens_dz(*_scn("n2n", 100, 6400))


@source("p_n2n_sc100_sc400_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n SSIM, 100 vs 400 scenes, sigma 25")
def p_n2n_sc100_sc400_ssim():
    return paired_t_p(*_scn_s("n2n", 100, 400))


@source("p_n2n_sc100_sc6400_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n SSIM, 100 vs 6400 scenes, sigma 25")
def p_n2n_sc100_sc6400_ssim():
    return paired_t_p(*_scn_s("n2n", 100, 6400))


@source("p_n2n_sc400_sc1600", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n PSNR, 400 vs 1600 scenes, sigma 25")
def p_n2n_sc400_sc1600():
    return paired_t_p(*_scn("n2n", 400, 1600))


@source("p_n2n_sc400_sc6400", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n PSNR, 400 vs 6400 scenes, sigma 25")
def p_n2n_sc400_sc6400():
    return paired_t_p(*_scn("n2n", 400, 6400))


@source("cilo_n2n_sc400_sc6400", means="95% t-interval, low end, paired by seed: n2n PSNR (dB) at 400 minus at 6400 scenes, sigma 25")
def cilo_n2n_sc400_sc6400():
    return t_ci95_low(*_scn("n2n", 400, 6400))


@source("cihi_n2n_sc400_sc6400", means="95% t-interval, high end, paired by seed: n2n PSNR (dB) at 400 minus at 6400 scenes, sigma 25")
def cihi_n2n_sc400_sc6400():
    return t_ci95_high(*_scn("n2n", 400, 6400))


@source("ptost_n2n_sc400_sc6400", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n PSNR, 400 vs 6400 scenes, sigma 25")
def ptost_n2n_sc400_sc6400():
    return _tost(_scn("n2n", 400, 6400))


@source("p_n2n_sc1600_sc6400", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n PSNR, 1600 vs 6400 scenes, sigma 25")
def p_n2n_sc1600_sc6400():
    return paired_t_p(*_scn("n2n", 1600, 6400))


@source("p_n2s_sc100_sc400", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2s PSNR, 100 vs 400 scenes, sigma 25")
def p_n2s_sc100_sc400():
    return paired_t_p(*_scn("n2s", 100, 400))


@source("p_n2s_sc100_sc1600", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2s PSNR, 100 vs 1600 scenes, sigma 25")
def p_n2s_sc100_sc1600():
    return paired_t_p(*_scn("n2s", 100, 1600))


@source("p_n2s_sc100_sc6400", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2s PSNR, 100 vs 6400 scenes, sigma 25")
def p_n2s_sc100_sc6400():
    return paired_t_p(*_scn("n2s", 100, 6400))


@source("cilo_n2s_sc100_sc6400", means="95% t-interval, low end, paired by seed: n2s PSNR (dB) at 100 minus at 6400 scenes, sigma 25")
def cilo_n2s_sc100_sc6400():
    return t_ci95_low(*_scn("n2s", 100, 6400))


@source("cihi_n2s_sc100_sc6400", means="95% t-interval, high end, paired by seed: n2s PSNR (dB) at 100 minus at 6400 scenes, sigma 25")
def cihi_n2s_sc100_sc6400():
    return t_ci95_high(*_scn("n2s", 100, 6400))


@source("ptost_n2s_sc100_sc6400", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2s PSNR, 100 vs 6400 scenes, sigma 25")
def ptost_n2s_sc100_sc6400():
    return _tost(_scn("n2s", 100, 6400))


@source("p_n2s_sc400_sc1600", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2s PSNR, 400 vs 1600 scenes, sigma 25")
def p_n2s_sc400_sc1600():
    return paired_t_p(*_scn("n2s", 400, 1600))


@source("p_n2s_sc400_sc6400", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2s PSNR, 400 vs 6400 scenes, sigma 25")
def p_n2s_sc400_sc6400():
    return paired_t_p(*_scn("n2s", 400, 6400))


@source("p_n2s_sc1600_sc6400", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2s PSNR, 1600 vs 6400 scenes, sigma 25")
def p_n2s_sc1600_sc6400():
    return paired_t_p(*_scn("n2s", 1600, 6400))


@source("p_n2s_sc100_sc13600", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2s PSNR, 100 vs 13600 scenes, sigma 25")
def p_n2s_sc100_sc13600():
    return paired_t_p(*_scn("n2s", 100, 13600))


@source("cilo_n2s_sc100_sc13600", means="95% t-interval, low end, paired by seed: n2s PSNR (dB) at 100 minus at 13600 scenes, sigma 25")
def cilo_n2s_sc100_sc13600():
    return t_ci95_low(*_scn("n2s", 100, 13600))


@source("cihi_n2s_sc100_sc13600", means="95% t-interval, high end, paired by seed: n2s PSNR (dB) at 100 minus at 13600 scenes, sigma 25")
def cihi_n2s_sc100_sc13600():
    return t_ci95_high(*_scn("n2s", 100, 13600))


@source("ptost_n2s_sc100_sc13600", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2s PSNR, 100 vs 13600 scenes, sigma 25")
def ptost_n2s_sc100_sc13600():
    return _tost(_scn("n2s", 100, 13600))


# Slopes of PSNR against log2(scenes) --------------------------------------------------------------------------------------

@source("slope_scene_n2c", means="mean over 3 seeds of the PSNR slope (dB per doubling of scenes), n2c, sigma 25, 100/400/1600/6400 scenes")
def slope_scene_n2c():
    return _mean(_slopes("n2c", (100, 400, 1600, 6400))[0])


@source("p_slope_scene_n2c", means="p-value, one-sample t-test over 3 per-seed slopes against zero: n2c PSNR on log2(scenes), sigma 25, 100 to 6400 scenes")
def p_slope_scene_n2c():
    return paired_t_p(*_slopes("n2c", (100, 400, 1600, 6400)))


@source("cilo_slope_scene_n2c", means="95% t-interval, low end of the PSNR slope (dB per doubling), n2c, sigma 25, 100 to 6400 scenes, 3 seeds")
def cilo_slope_scene_n2c():
    return t_ci95_low(*_slopes("n2c", (100, 400, 1600, 6400)))


@source("cihi_slope_scene_n2c", means="95% t-interval, high end of the PSNR slope (dB per doubling), n2c, sigma 25, 100 to 6400 scenes, 3 seeds")
def cihi_slope_scene_n2c():
    return t_ci95_high(*_slopes("n2c", (100, 400, 1600, 6400)))


@source("slope_scene_n2n", means="mean over 3 seeds of the PSNR slope (dB per doubling of scenes), n2n, sigma 25, 100/400/1600/6400 scenes")
def slope_scene_n2n():
    return _mean(_slopes("n2n", (100, 400, 1600, 6400))[0])


@source("p_slope_scene_n2n", means="p-value, one-sample t-test over 3 per-seed slopes against zero: n2n PSNR on log2(scenes), sigma 25, 100 to 6400 scenes")
def p_slope_scene_n2n():
    return paired_t_p(*_slopes("n2n", (100, 400, 1600, 6400)))


@source("cilo_slope_scene_n2n", means="95% t-interval, low end of the PSNR slope (dB per doubling), n2n, sigma 25, 100 to 6400 scenes, 3 seeds")
def cilo_slope_scene_n2n():
    return t_ci95_low(*_slopes("n2n", (100, 400, 1600, 6400)))


@source("cihi_slope_scene_n2n", means="95% t-interval, high end of the PSNR slope (dB per doubling), n2n, sigma 25, 100 to 6400 scenes, 3 seeds")
def cihi_slope_scene_n2n():
    return t_ci95_high(*_slopes("n2n", (100, 400, 1600, 6400)))


@source("slope_scene_n2s", means="mean over 3 seeds of the PSNR slope (dB per doubling of scenes), n2s, sigma 25, 100/400/1600/6400 scenes")
def slope_scene_n2s():
    return _mean(_slopes("n2s", (100, 400, 1600, 6400))[0])


@source("p_slope_scene_n2s", means="p-value, one-sample t-test over 3 per-seed slopes against zero: n2s PSNR on log2(scenes), sigma 25, 100 to 6400 scenes")
def p_slope_scene_n2s():
    return paired_t_p(*_slopes("n2s", (100, 400, 1600, 6400)))


@source("cilo_slope_scene_n2s", means="95% t-interval, low end of the PSNR slope (dB per doubling), n2s, sigma 25, 100 to 6400 scenes, 3 seeds")
def cilo_slope_scene_n2s():
    return t_ci95_low(*_slopes("n2s", (100, 400, 1600, 6400)))


@source("cihi_slope_scene_n2s", means="95% t-interval, high end of the PSNR slope (dB per doubling), n2s, sigma 25, 100 to 6400 scenes, 3 seeds")
def cihi_slope_scene_n2s():
    return t_ci95_high(*_slopes("n2s", (100, 400, 1600, 6400)))


@source("slope_scene_n2n_from400", means="mean over 3 seeds of the PSNR slope (dB per doubling of scenes), n2n, sigma 25, 400/1600/6400 scenes")
def slope_scene_n2n_from400():
    return _mean(_slopes("n2n", (400, 1600, 6400))[0])


@source("p_slope_scene_n2n_from400", means="p-value, one-sample t-test over 3 per-seed slopes against zero: n2n PSNR on log2(scenes), sigma 25, 400 to 6400 scenes")
def p_slope_scene_n2n_from400():
    return paired_t_p(*_slopes("n2n", (400, 1600, 6400)))


@source("cilo_slope_scene_n2n_from400", means="95% t-interval, low end of the PSNR slope (dB per doubling), n2n, sigma 25, 400 to 6400 scenes, 3 seeds")
def cilo_slope_scene_n2n_from400():
    return t_ci95_low(*_slopes("n2n", (400, 1600, 6400)))


@source("cihi_slope_scene_n2n_from400", means="95% t-interval, high end of the PSNR slope (dB per doubling), n2n, sigma 25, 400 to 6400 scenes, 3 seeds")
def cihi_slope_scene_n2n_from400():
    return t_ci95_high(*_slopes("n2n", (400, 1600, 6400)))


# 7.7 Equal shot budgets, sigma 25: strategies with two or more shots against each other ------------------------------------

@source("p_b1700_n2n_avg4", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 4-shot-average PSNR, 1700 shots, sigma 25")
def p_b1700_n2n_avg4():
    return paired_t_p(*_bud("n2n", "n2c_avg4", 1700))


@source("cilo_b1700_n2n_avg4", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus 4-shot-average, 1700 shots, sigma 25")
def cilo_b1700_n2n_avg4():
    return t_ci95_low(*_bud("n2n", "n2c_avg4", 1700))


@source("cihi_b1700_n2n_avg4", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus 4-shot-average, 1700 shots, sigma 25")
def cihi_b1700_n2n_avg4():
    return t_ci95_high(*_bud("n2n", "n2c_avg4", 1700))


@source("ptost_b1700_n2n_avg4", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs 4-shot-average PSNR, 1700 shots, sigma 25")
def ptost_b1700_n2n_avg4():
    return _tost(_bud("n2n", "n2c_avg4", 1700))


@source("p_b1700_n2n_avg16", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 16-shot-average PSNR, 1700 shots, sigma 25")
def p_b1700_n2n_avg16():
    return paired_t_p(*_bud("n2n", "n2c_avg16", 1700))


@source("cilo_b1700_n2n_avg16", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus 16-shot-average, 1700 shots, sigma 25")
def cilo_b1700_n2n_avg16():
    return t_ci95_low(*_bud("n2n", "n2c_avg16", 1700))


@source("cihi_b1700_n2n_avg16", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus 16-shot-average, 1700 shots, sigma 25")
def cihi_b1700_n2n_avg16():
    return t_ci95_high(*_bud("n2n", "n2c_avg16", 1700))


@source("ptost_b1700_n2n_avg16", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs 16-shot-average PSNR, 1700 shots, sigma 25")
def ptost_b1700_n2n_avg16():
    return _tost(_bud("n2n", "n2c_avg16", 1700))


@source("p_b1700_avg4_avg16", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot vs 16-shot-average PSNR, 1700 shots, sigma 25")
def p_b1700_avg4_avg16():
    return paired_t_p(*_bud("n2c_avg4", "n2c_avg16", 1700))


@source("cilo_b1700_avg4_avg16", means="95% t-interval, low end, paired by seed: PSNR (dB) 4-shot minus 16-shot-average, 1700 shots, sigma 25")
def cilo_b1700_avg4_avg16():
    return t_ci95_low(*_bud("n2c_avg4", "n2c_avg16", 1700))


@source("cihi_b1700_avg4_avg16", means="95% t-interval, high end, paired by seed: PSNR (dB) 4-shot minus 16-shot-average, 1700 shots, sigma 25")
def cihi_b1700_avg4_avg16():
    return t_ci95_high(*_bud("n2c_avg4", "n2c_avg16", 1700))


@source("ptost_b1700_avg4_avg16", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): 4-shot vs 16-shot-average PSNR, 1700 shots, sigma 25")
def ptost_b1700_avg4_avg16():
    return _tost(_bud("n2c_avg4", "n2c_avg16", 1700))


@source("p_b6800_n2n_avg4", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 4-shot-average PSNR, 6800 shots, sigma 25")
def p_b6800_n2n_avg4():
    return paired_t_p(*_bud("n2n", "n2c_avg4", 6800))


@source("cilo_b6800_n2n_avg4", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus 4-shot-average, 6800 shots, sigma 25")
def cilo_b6800_n2n_avg4():
    return t_ci95_low(*_bud("n2n", "n2c_avg4", 6800))


@source("cihi_b6800_n2n_avg4", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus 4-shot-average, 6800 shots, sigma 25")
def cihi_b6800_n2n_avg4():
    return t_ci95_high(*_bud("n2n", "n2c_avg4", 6800))


@source("ptost_b6800_n2n_avg4", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs 4-shot-average PSNR, 6800 shots, sigma 25")
def ptost_b6800_n2n_avg4():
    return _tost(_bud("n2n", "n2c_avg4", 6800))


@source("p_b6800_n2n_avg16", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 16-shot-average PSNR, 6800 shots, sigma 25")
def p_b6800_n2n_avg16():
    return paired_t_p(*_bud("n2n", "n2c_avg16", 6800))


@source("cilo_b6800_n2n_avg16", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus 16-shot-average, 6800 shots, sigma 25")
def cilo_b6800_n2n_avg16():
    return t_ci95_low(*_bud("n2n", "n2c_avg16", 6800))


@source("cihi_b6800_n2n_avg16", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus 16-shot-average, 6800 shots, sigma 25")
def cihi_b6800_n2n_avg16():
    return t_ci95_high(*_bud("n2n", "n2c_avg16", 6800))


@source("ptost_b6800_n2n_avg16", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs 16-shot-average PSNR, 6800 shots, sigma 25")
def ptost_b6800_n2n_avg16():
    return _tost(_bud("n2n", "n2c_avg16", 6800))


@source("p_b6800_avg4_avg16", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot vs 16-shot-average PSNR, 6800 shots, sigma 25")
def p_b6800_avg4_avg16():
    return paired_t_p(*_bud("n2c_avg4", "n2c_avg16", 6800))


@source("cilo_b6800_avg4_avg16", means="95% t-interval, low end, paired by seed: PSNR (dB) 4-shot minus 16-shot-average, 6800 shots, sigma 25")
def cilo_b6800_avg4_avg16():
    return t_ci95_low(*_bud("n2c_avg4", "n2c_avg16", 6800))


@source("cihi_b6800_avg4_avg16", means="95% t-interval, high end, paired by seed: PSNR (dB) 4-shot minus 16-shot-average, 6800 shots, sigma 25")
def cihi_b6800_avg4_avg16():
    return t_ci95_high(*_bud("n2c_avg4", "n2c_avg16", 6800))


@source("ptost_b6800_avg4_avg16", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): 4-shot vs 16-shot-average PSNR, 6800 shots, sigma 25")
def ptost_b6800_avg4_avg16():
    return _tost(_bud("n2c_avg4", "n2c_avg16", 6800))


@source("p_b13600_n2n_avg4", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 4-shot-average PSNR, 13600 shots, sigma 25")
def p_b13600_n2n_avg4():
    return paired_t_p(*_bud("n2n", "n2c_avg4", 13600))


@source("cilo_b13600_n2n_avg4", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus 4-shot-average, 13600 shots, sigma 25")
def cilo_b13600_n2n_avg4():
    return t_ci95_low(*_bud("n2n", "n2c_avg4", 13600))


@source("cihi_b13600_n2n_avg4", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus 4-shot-average, 13600 shots, sigma 25")
def cihi_b13600_n2n_avg4():
    return t_ci95_high(*_bud("n2n", "n2c_avg4", 13600))


@source("ptost_b13600_n2n_avg4", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs 4-shot-average PSNR, 13600 shots, sigma 25")
def ptost_b13600_n2n_avg4():
    return _tost(_bud("n2n", "n2c_avg4", 13600))


@source("p_b13600_n2n_avg16", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 16-shot-average PSNR, 13600 shots, sigma 25")
def p_b13600_n2n_avg16():
    return paired_t_p(*_bud("n2n", "n2c_avg16", 13600))


@source("cilo_b13600_n2n_avg16", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus 16-shot-average, 13600 shots, sigma 25")
def cilo_b13600_n2n_avg16():
    return t_ci95_low(*_bud("n2n", "n2c_avg16", 13600))


@source("cihi_b13600_n2n_avg16", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus 16-shot-average, 13600 shots, sigma 25")
def cihi_b13600_n2n_avg16():
    return t_ci95_high(*_bud("n2n", "n2c_avg16", 13600))


@source("ptost_b13600_n2n_avg16", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs 16-shot-average PSNR, 13600 shots, sigma 25")
def ptost_b13600_n2n_avg16():
    return _tost(_bud("n2n", "n2c_avg16", 13600))


@source("p_b13600_avg4_avg16", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot vs 16-shot-average PSNR, 13600 shots, sigma 25")
def p_b13600_avg4_avg16():
    return paired_t_p(*_bud("n2c_avg4", "n2c_avg16", 13600))


@source("cilo_b13600_avg4_avg16", means="95% t-interval, low end, paired by seed: PSNR (dB) 4-shot minus 16-shot-average, 13600 shots, sigma 25")
def cilo_b13600_avg4_avg16():
    return t_ci95_low(*_bud("n2c_avg4", "n2c_avg16", 13600))


@source("cihi_b13600_avg4_avg16", means="95% t-interval, high end, paired by seed: PSNR (dB) 4-shot minus 16-shot-average, 13600 shots, sigma 25")
def cihi_b13600_avg4_avg16():
    return t_ci95_high(*_bud("n2c_avg4", "n2c_avg16", 13600))


@source("ptost_b13600_avg4_avg16", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): 4-shot vs 16-shot-average PSNR, 13600 shots, sigma 25")
def ptost_b13600_avg4_avg16():
    return _tost(_bud("n2c_avg4", "n2c_avg16", 13600))


@source("p_b1700_n2n_avg4_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 4-shot-average SSIM, 1700 shots, sigma 25")
def p_b1700_n2n_avg4_ssim():
    return paired_t_p(*_bud_s("n2n", "n2c_avg4", 1700))


@source("p_b1700_n2n_avg16_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 16-shot-average SSIM, 1700 shots, sigma 25")
def p_b1700_n2n_avg16_ssim():
    return paired_t_p(*_bud_s("n2n", "n2c_avg16", 1700))


@source("p_b1700_avg4_avg16_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot vs 16-shot-average SSIM, 1700 shots, sigma 25")
def p_b1700_avg4_avg16_ssim():
    return paired_t_p(*_bud_s("n2c_avg4", "n2c_avg16", 1700))


@source("p_b6800_n2n_avg4_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 4-shot-average SSIM, 6800 shots, sigma 25")
def p_b6800_n2n_avg4_ssim():
    return paired_t_p(*_bud_s("n2n", "n2c_avg4", 6800))


@source("p_b6800_n2n_avg16_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 16-shot-average SSIM, 6800 shots, sigma 25")
def p_b6800_n2n_avg16_ssim():
    return paired_t_p(*_bud_s("n2n", "n2c_avg16", 6800))


@source("p_b6800_avg4_avg16_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot vs 16-shot-average SSIM, 6800 shots, sigma 25")
def p_b6800_avg4_avg16_ssim():
    return paired_t_p(*_bud_s("n2c_avg4", "n2c_avg16", 6800))


@source("p_b13600_n2n_avg4_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 4-shot-average SSIM, 13600 shots, sigma 25")
def p_b13600_n2n_avg4_ssim():
    return paired_t_p(*_bud_s("n2n", "n2c_avg4", 13600))


@source("p_b13600_n2n_avg16_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs 16-shot-average SSIM, 13600 shots, sigma 25")
def p_b13600_n2n_avg16_ssim():
    return paired_t_p(*_bud_s("n2n", "n2c_avg16", 13600))


@source("p_b13600_avg4_avg16_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot vs 16-shot-average SSIM, 13600 shots, sigma 25")
def p_b13600_avg4_avg16_ssim():
    return paired_t_p(*_bud_s("n2c_avg4", "n2c_avg16", 13600))


# Equal shot budgets: each strategy with two or more shots against the blind spot ------------------------------------------

@source("p_b1700_n2n_n2s", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs n2s PSNR, 1700 shots, sigma 25")
def p_b1700_n2n_n2s():
    return paired_t_p(*_bud("n2n", "n2s", 1700))


@source("cilo_b1700_n2n_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, 1700 shots, sigma 25")
def cilo_b1700_n2n_n2s():
    return t_ci95_low(*_bud("n2n", "n2s", 1700))


@source("cihi_b1700_n2n_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, 1700 shots, sigma 25")
def cihi_b1700_n2n_n2s():
    return t_ci95_high(*_bud("n2n", "n2s", 1700))


@source("p_b1700_avg4_n2s", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot-average vs n2s PSNR, 1700 shots, sigma 25")
def p_b1700_avg4_n2s():
    return paired_t_p(*_bud("n2c_avg4", "n2s", 1700))


@source("cilo_b1700_avg4_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) 4-shot-average minus n2s, 1700 shots, sigma 25")
def cilo_b1700_avg4_n2s():
    return t_ci95_low(*_bud("n2c_avg4", "n2s", 1700))


@source("cihi_b1700_avg4_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) 4-shot-average minus n2s, 1700 shots, sigma 25")
def cihi_b1700_avg4_n2s():
    return t_ci95_high(*_bud("n2c_avg4", "n2s", 1700))


@source("p_b1700_avg16_n2s", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 16-shot-average vs n2s PSNR, 1700 shots, sigma 25")
def p_b1700_avg16_n2s():
    return paired_t_p(*_bud("n2c_avg16", "n2s", 1700))


@source("cilo_b1700_avg16_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) 16-shot-average minus n2s, 1700 shots, sigma 25")
def cilo_b1700_avg16_n2s():
    return t_ci95_low(*_bud("n2c_avg16", "n2s", 1700))


@source("cihi_b1700_avg16_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) 16-shot-average minus n2s, 1700 shots, sigma 25")
def cihi_b1700_avg16_n2s():
    return t_ci95_high(*_bud("n2c_avg16", "n2s", 1700))


@source("p_b6800_n2n_n2s", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs n2s PSNR, 6800 shots, sigma 25")
def p_b6800_n2n_n2s():
    return paired_t_p(*_bud("n2n", "n2s", 6800))


@source("cilo_b6800_n2n_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, 6800 shots, sigma 25")
def cilo_b6800_n2n_n2s():
    return t_ci95_low(*_bud("n2n", "n2s", 6800))


@source("cihi_b6800_n2n_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, 6800 shots, sigma 25")
def cihi_b6800_n2n_n2s():
    return t_ci95_high(*_bud("n2n", "n2s", 6800))


@source("p_b6800_avg4_n2s", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot-average vs n2s PSNR, 6800 shots, sigma 25")
def p_b6800_avg4_n2s():
    return paired_t_p(*_bud("n2c_avg4", "n2s", 6800))


@source("cilo_b6800_avg4_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) 4-shot-average minus n2s, 6800 shots, sigma 25")
def cilo_b6800_avg4_n2s():
    return t_ci95_low(*_bud("n2c_avg4", "n2s", 6800))


@source("cihi_b6800_avg4_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) 4-shot-average minus n2s, 6800 shots, sigma 25")
def cihi_b6800_avg4_n2s():
    return t_ci95_high(*_bud("n2c_avg4", "n2s", 6800))


@source("p_b6800_avg16_n2s", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 16-shot-average vs n2s PSNR, 6800 shots, sigma 25")
def p_b6800_avg16_n2s():
    return paired_t_p(*_bud("n2c_avg16", "n2s", 6800))


@source("cilo_b6800_avg16_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) 16-shot-average minus n2s, 6800 shots, sigma 25")
def cilo_b6800_avg16_n2s():
    return t_ci95_low(*_bud("n2c_avg16", "n2s", 6800))


@source("cihi_b6800_avg16_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) 16-shot-average minus n2s, 6800 shots, sigma 25")
def cihi_b6800_avg16_n2s():
    return t_ci95_high(*_bud("n2c_avg16", "n2s", 6800))


@source("p_b13600_n2n_n2s", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs n2s PSNR, 13600 shots, sigma 25")
def p_b13600_n2n_n2s():
    return paired_t_p(*_bud("n2n", "n2s", 13600))


@source("cilo_b13600_n2n_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus n2s, 13600 shots, sigma 25")
def cilo_b13600_n2n_n2s():
    return t_ci95_low(*_bud("n2n", "n2s", 13600))


@source("cihi_b13600_n2n_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus n2s, 13600 shots, sigma 25")
def cihi_b13600_n2n_n2s():
    return t_ci95_high(*_bud("n2n", "n2s", 13600))


@source("p_b13600_avg4_n2s", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot-average vs n2s PSNR, 13600 shots, sigma 25")
def p_b13600_avg4_n2s():
    return paired_t_p(*_bud("n2c_avg4", "n2s", 13600))


@source("cilo_b13600_avg4_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) 4-shot-average minus n2s, 13600 shots, sigma 25")
def cilo_b13600_avg4_n2s():
    return t_ci95_low(*_bud("n2c_avg4", "n2s", 13600))


@source("cihi_b13600_avg4_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) 4-shot-average minus n2s, 13600 shots, sigma 25")
def cihi_b13600_avg4_n2s():
    return t_ci95_high(*_bud("n2c_avg4", "n2s", 13600))


@source("p_b13600_avg16_n2s", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 16-shot-average vs n2s PSNR, 13600 shots, sigma 25")
def p_b13600_avg16_n2s():
    return paired_t_p(*_bud("n2c_avg16", "n2s", 13600))


@source("cilo_b13600_avg16_n2s", means="95% t-interval, low end, paired by seed: PSNR (dB) 16-shot-average minus n2s, 13600 shots, sigma 25")
def cilo_b13600_avg16_n2s():
    return t_ci95_low(*_bud("n2c_avg16", "n2s", 13600))


@source("cihi_b13600_avg16_n2s", means="95% t-interval, high end, paired by seed: PSNR (dB) 16-shot-average minus n2s, 13600 shots, sigma 25")
def cihi_b13600_avg16_n2s():
    return t_ci95_high(*_bud("n2c_avg16", "n2s", 13600))


@source("p_b1700_n2n_n2s_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs n2s SSIM, 1700 shots, sigma 25")
def p_b1700_n2n_n2s_ssim():
    return paired_t_p(*_bud_s("n2n", "n2s", 1700))


@source("p_b1700_avg4_n2s_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot-average vs n2s SSIM, 1700 shots, sigma 25")
def p_b1700_avg4_n2s_ssim():
    return paired_t_p(*_bud_s("n2c_avg4", "n2s", 1700))


@source("p_b1700_avg16_n2s_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 16-shot-average vs n2s SSIM, 1700 shots, sigma 25")
def p_b1700_avg16_n2s_ssim():
    return paired_t_p(*_bud_s("n2c_avg16", "n2s", 1700))


@source("p_b6800_n2n_n2s_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs n2s SSIM, 6800 shots, sigma 25")
def p_b6800_n2n_n2s_ssim():
    return paired_t_p(*_bud_s("n2n", "n2s", 6800))


@source("p_b6800_avg4_n2s_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot-average vs n2s SSIM, 6800 shots, sigma 25")
def p_b6800_avg4_n2s_ssim():
    return paired_t_p(*_bud_s("n2c_avg4", "n2s", 6800))


@source("p_b6800_avg16_n2s_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 16-shot-average vs n2s SSIM, 6800 shots, sigma 25")
def p_b6800_avg16_n2s_ssim():
    return paired_t_p(*_bud_s("n2c_avg16", "n2s", 6800))


@source("p_b13600_n2n_n2s_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n vs n2s SSIM, 13600 shots, sigma 25")
def p_b13600_n2n_n2s_ssim():
    return paired_t_p(*_bud_s("n2n", "n2s", 13600))


@source("p_b13600_avg4_n2s_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot-average vs n2s SSIM, 13600 shots, sigma 25")
def p_b13600_avg4_n2s_ssim():
    return paired_t_p(*_bud_s("n2c_avg4", "n2s", 13600))


@source("p_b13600_avg16_n2s_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 16-shot-average vs n2s SSIM, 13600 shots, sigma 25")
def p_b13600_avg16_n2s_ssim():
    return paired_t_p(*_bud_s("n2c_avg16", "n2s", 13600))


# Does a method gain from a larger budget? a = 1700 shots, b = 13600 shots -------------------------------------------------

@source("p_n2n_b1700_b13600", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n PSNR, 1700 vs 13600 shots, sigma 25")
def p_n2n_b1700_b13600():
    return paired_t_p(*_ends("n2n"))


@source("cilo_n2n_b1700_b13600", means="95% t-interval, low end, paired by seed: n2n PSNR (dB) at 1700 minus at 13600 shots, sigma 25")
def cilo_n2n_b1700_b13600():
    return t_ci95_low(*_ends("n2n"))


@source("cihi_n2n_b1700_b13600", means="95% t-interval, high end, paired by seed: n2n PSNR (dB) at 1700 minus at 13600 shots, sigma 25")
def cihi_n2n_b1700_b13600():
    return t_ci95_high(*_ends("n2n"))


@source("ptost_n2n_b1700_b13600", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n PSNR, 1700 vs 13600 shots, sigma 25")
def ptost_n2n_b1700_b13600():
    return _tost(_ends("n2n"))


@source("p_avg4_b1700_b13600", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 4-shot-average PSNR, 1700 vs 13600 shots, sigma 25")
def p_avg4_b1700_b13600():
    return paired_t_p(*_ends("n2c_avg4"))


@source("cilo_avg4_b1700_b13600", means="95% t-interval, low end, paired by seed: 4-shot-average PSNR (dB) at 1700 minus at 13600 shots, sigma 25")
def cilo_avg4_b1700_b13600():
    return t_ci95_low(*_ends("n2c_avg4"))


@source("cihi_avg4_b1700_b13600", means="95% t-interval, high end, paired by seed: 4-shot-average PSNR (dB) at 1700 minus at 13600 shots, sigma 25")
def cihi_avg4_b1700_b13600():
    return t_ci95_high(*_ends("n2c_avg4"))


@source("ptost_avg4_b1700_b13600", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): 4-shot-average PSNR, 1700 vs 13600 shots, sigma 25")
def ptost_avg4_b1700_b13600():
    return _tost(_ends("n2c_avg4"))


@source("p_avg16_b1700_b13600", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): 16-shot-average PSNR, 1700 vs 13600 shots, sigma 25")
def p_avg16_b1700_b13600():
    return paired_t_p(*_ends("n2c_avg16"))


@source("cilo_avg16_b1700_b13600", means="95% t-interval, low end, paired by seed: 16-shot-average PSNR (dB) at 1700 minus at 13600 shots, sigma 25")
def cilo_avg16_b1700_b13600():
    return t_ci95_low(*_ends("n2c_avg16"))


@source("cihi_avg16_b1700_b13600", means="95% t-interval, high end, paired by seed: 16-shot-average PSNR (dB) at 1700 minus at 13600 shots, sigma 25")
def cihi_avg16_b1700_b13600():
    return t_ci95_high(*_ends("n2c_avg16"))


@source("ptost_avg16_b1700_b13600", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): 16-shot-average PSNR, 1700 vs 13600 shots, sigma 25")
def ptost_avg16_b1700_b13600():
    return _tost(_ends("n2c_avg16"))


@source("p_n2s_b1700_b13600", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2s PSNR, 1700 vs 13600 shots, sigma 25")
def p_n2s_b1700_b13600():
    return paired_t_p(*_ends("n2s"))


@source("cilo_n2s_b1700_b13600", means="95% t-interval, low end, paired by seed: n2s PSNR (dB) at 1700 minus at 13600 shots, sigma 25")
def cilo_n2s_b1700_b13600():
    return t_ci95_low(*_ends("n2s"))


@source("cihi_n2s_b1700_b13600", means="95% t-interval, high end, paired by seed: n2s PSNR (dB) at 1700 minus at 13600 shots, sigma 25")
def cihi_n2s_b1700_b13600():
    return t_ci95_high(*_ends("n2s"))


@source("ptost_n2s_b1700_b13600", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2s PSNR, 1700 vs 13600 shots, sigma 25")
def ptost_n2s_b1700_b13600():
    return _tost(_ends("n2s"))


# 7.8 Few Noise2Noise scenes against larger shot budgets, sigma 25 ----------------------------------------------------------

@source("p_n2n100_n2s13600", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n 100 scenes (200 shots) vs n2s 13600 shots, PSNR, sigma 25")
def p_n2n100_n2s13600():
    return paired_t_p(*_few(100, "n2s", 13600))


@source("cilo_n2n100_n2s13600", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n 100 scenes (200 shots) minus n2s 13600 shots, sigma 25")
def cilo_n2n100_n2s13600():
    return t_ci95_low(*_few(100, "n2s", 13600))


@source("cihi_n2n100_n2s13600", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n 100 scenes (200 shots) minus n2s 13600 shots, sigma 25")
def cihi_n2n100_n2s13600():
    return t_ci95_high(*_few(100, "n2s", 13600))


@source("dz_n2n100_n2s13600", means="Cohen's dz of the per-seed PSNR differences n2n 100 scenes minus n2s 13600 shots, sigma 25 (3 seeds)")
def dz_n2n100_n2s13600():
    return cohens_dz(*_few(100, "n2s", 13600))


@source("p_n2n100_n2s13600_ssim", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n 100 scenes (200 shots) vs n2s 13600 shots, SSIM, sigma 25")
def p_n2n100_n2s13600_ssim():
    return paired_t_p(_ssims("n2n", 25, 100), _ssims_budget("n2s", 13600))


@source("p_n2n100_avg16b1700", means="p-value, paired t-test over 3 seeds (same 100 scenes, shot-0 noise, init): n2n (200 shots) vs 16-shot-average (1700 shots), PSNR, sigma 25")
def p_n2n100_avg16b1700():
    return paired_t_p(*_few(100, "n2c_avg16", 1700))


@source("cilo_n2n100_avg16b1700", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n 100 scenes minus 16-shot-average at 1700 shots, sigma 25")
def cilo_n2n100_avg16b1700():
    return t_ci95_low(*_few(100, "n2c_avg16", 1700))


@source("cihi_n2n100_avg16b1700", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n 100 scenes minus 16-shot-average at 1700 shots, sigma 25")
def cihi_n2n100_avg16b1700():
    return t_ci95_high(*_few(100, "n2c_avg16", 1700))


@source("ptost_n2n100_avg16b1700", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n 100 scenes vs 16-shot-average at 1700 shots, PSNR, sigma 25")
def ptost_n2n100_avg16b1700():
    return _tost(_few(100, "n2c_avg16", 1700))


@source("p_n2n100_avg4b1700", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n 100 scenes (200 shots) vs 4-shot-average (1700 shots), PSNR, sigma 25")
def p_n2n100_avg4b1700():
    return paired_t_p(*_few(100, "n2c_avg4", 1700))


@source("cilo_n2n100_avg4b1700", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n 100 scenes minus 4-shot-average at 1700 shots, sigma 25")
def cilo_n2n100_avg4b1700():
    return t_ci95_low(*_few(100, "n2c_avg4", 1700))


@source("cihi_n2n100_avg4b1700", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n 100 scenes minus 4-shot-average at 1700 shots, sigma 25")
def cihi_n2n100_avg4b1700():
    return t_ci95_high(*_few(100, "n2c_avg4", 1700))


@source("p_n2n100_n2nb1700", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n 100 scenes (200 shots) vs n2n at 1700 shots, PSNR, sigma 25")
def p_n2n100_n2nb1700():
    return paired_t_p(*_few(100, "n2n", 1700))


@source("cilo_n2n100_n2nb1700", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n 100 scenes minus n2n at 1700 shots, sigma 25")
def cilo_n2n100_n2nb1700():
    return t_ci95_low(*_few(100, "n2n", 1700))


@source("cihi_n2n100_n2nb1700", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n 100 scenes minus n2n at 1700 shots, sigma 25")
def cihi_n2n100_n2nb1700():
    return t_ci95_high(*_few(100, "n2n", 1700))


@source("p_n2n400_avg16b1700", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n 400 scenes (800 shots) vs 16-shot-average (1700 shots), PSNR, sigma 25")
def p_n2n400_avg16b1700():
    return paired_t_p(*_few(400, "n2c_avg16", 1700))


@source("cilo_n2n400_avg16b1700", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n 400 scenes minus 16-shot-average at 1700 shots, sigma 25")
def cilo_n2n400_avg16b1700():
    return t_ci95_low(*_few(400, "n2c_avg16", 1700))


@source("cihi_n2n400_avg16b1700", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n 400 scenes minus 16-shot-average at 1700 shots, sigma 25")
def cihi_n2n400_avg16b1700():
    return t_ci95_high(*_few(400, "n2c_avg16", 1700))


@source("ptost_n2n400_avg16b1700", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n 400 scenes vs 16-shot-average at 1700 shots, PSNR, sigma 25")
def ptost_n2n400_avg16b1700():
    return _tost(_few(400, "n2c_avg16", 1700))


@source("p_n2n400_avg4b1700", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n 400 scenes (800 shots) vs 4-shot-average (1700 shots), PSNR, sigma 25")
def p_n2n400_avg4b1700():
    return paired_t_p(*_few(400, "n2c_avg4", 1700))


@source("cilo_n2n400_avg4b1700", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n 400 scenes minus 4-shot-average at 1700 shots, sigma 25")
def cilo_n2n400_avg4b1700():
    return t_ci95_low(*_few(400, "n2c_avg4", 1700))


@source("cihi_n2n400_avg4b1700", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n 400 scenes minus 4-shot-average at 1700 shots, sigma 25")
def cihi_n2n400_avg4b1700():
    return t_ci95_high(*_few(400, "n2c_avg4", 1700))


@source("ptost_n2n400_avg4b1700", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n 400 scenes vs 4-shot-average at 1700 shots, PSNR, sigma 25")
def ptost_n2n400_avg4b1700():
    return _tost(_few(400, "n2c_avg4", 1700))


@source("p_n2n400_n2nb1700", means="p-value, paired t-test over 3 seeds (paired by seed; scene subsets differ): n2n 400 scenes (800 shots) vs n2n at 1700 shots, PSNR, sigma 25")
def p_n2n400_n2nb1700():
    return paired_t_p(*_few(400, "n2n", 1700))


@source("cilo_n2n400_n2nb1700", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n 400 scenes minus n2n at 1700 shots, sigma 25")
def cilo_n2n400_n2nb1700():
    return t_ci95_low(*_few(400, "n2n", 1700))


@source("cihi_n2n400_n2nb1700", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n 400 scenes minus n2n at 1700 shots, sigma 25")
def cihi_n2n400_n2nb1700():
    return t_ci95_high(*_few(400, "n2n", 1700))


@source("ptost_n2n400_n2nb1700", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n 400 scenes vs n2n at 1700 shots, PSNR, sigma 25")
def ptost_n2n400_n2nb1700():
    return _tost(_few(400, "n2n", 1700))


# Clean target against the 16-shot-average target at the same scene count (same scenes) ------------------------------------

@source("p_sc100_n2c_avg16", means="p-value, paired t-test over 3 seeds (same scenes, shot-0 noise, init): n2c vs 16-shot-average PSNR, sigma 25, 100 scenes")
def p_sc100_n2c_avg16():
    return paired_t_p(*_at("n2c", "n2c_avg16", 25, 100))


@source("cilo_sc100_n2c_avg16", means="95% t-interval, low end, paired by seed: PSNR (dB) n2c minus 16-shot-average, sigma 25, 100 scenes")
def cilo_sc100_n2c_avg16():
    return t_ci95_low(*_at("n2c", "n2c_avg16", 25, 100))


@source("cihi_sc100_n2c_avg16", means="95% t-interval, high end, paired by seed: PSNR (dB) n2c minus 16-shot-average, sigma 25, 100 scenes")
def cihi_sc100_n2c_avg16():
    return t_ci95_high(*_at("n2c", "n2c_avg16", 25, 100))


@source("p_sc400_n2c_avg16", means="p-value, paired t-test over 3 seeds (same scenes, shot-0 noise, init): n2c vs 16-shot-average PSNR, sigma 25, 400 scenes")
def p_sc400_n2c_avg16():
    return paired_t_p(*_at("n2c", "n2c_avg16", 25, 400))


@source("cilo_sc400_n2c_avg16", means="95% t-interval, low end, paired by seed: PSNR (dB) n2c minus 16-shot-average, sigma 25, 400 scenes")
def cilo_sc400_n2c_avg16():
    return t_ci95_low(*_at("n2c", "n2c_avg16", 25, 400))


@source("cihi_sc400_n2c_avg16", means="95% t-interval, high end, paired by seed: PSNR (dB) n2c minus 16-shot-average, sigma 25, 400 scenes")
def cihi_sc400_n2c_avg16():
    return t_ci95_high(*_at("n2c", "n2c_avg16", 25, 400))


# Largest blind-spot run, read from the run records ------------------------------------------------------------------------

@source("scenes_n2s_largest", means="largest number of training scenes of any blind-spot run at the shot-budget noise level (sigma 25), read from the run records")
def scenes_n2s_largest():
    sigma = _cfg()["e3_shots"]["sigma"]
    return max(r["scenes"] for r in _all_runs() if r["method"] == "n2s" and r["sigma"] == sigma)


# Magnitudes the prose states as "x dB lower" (editor) ----------------------------------------------------------------------

@source("drop_n2n_scenes100_400", means="Noise2Noise, sigma 25: how much lower (PSNR dB, positive) the 3-seed mean is at the smallest scene count (100) than at the second-smallest (400)")
def drop_n2n_scenes100_400():
    e2 = _cfg()["e2_scenes"]
    first, second = sorted(e2["scenes"])[:2]
    return _psnr("n2n", e2["sigma"], second) - _psnr("n2n", e2["sigma"], first)


@source("deficit_n2n_avg16_n100", means="how much lower (PSNR dB, positive) Noise2Noise is than the 16-shot average, both on 100 scenes, sigma 25, 3-seed means")
def deficit_n2n_avg16_n100():
    return -diff_n2n_avg16_n100()


@source("deficit_n2s_nlm_s25", means="how much lower (PSNR dB, positive) the blind spot (1600 scenes, 3-seed mean) is than non-local means, sigma 25")
def deficit_n2s_nlm_s25():
    return -diff_n2s_nlm_s25()


@source("qual_absdiff_p10", means="one image (10th-percentile case): absolute PSNR difference (dB) between Noise2Noise and clean target, sigma 50, 1600 scenes, seed 0")
def qual_absdiff_p10():
    return abs(qual_diff_p10())


# Revision 1: same-scene tests of extra shots, the 400 vs 6400 gap and the per-image consistency of the headline lead -----

@source("seeddiff_n2n_avg16_n100_max", means="least negative same-seed PSNR difference (dB) Noise2Noise (200 shots) minus 16-shot average (1700 shots), same 100 scenes, 3 seeds, sigma 25; negative = 16-shot average higher in every seed")
def seeddiff_n2n_avg16_n100_max():
    a, b = _psnrs("n2n", 25, 100), _psnrs("n2c_avg16", 25, 100)
    return max(x - y for x, y in zip(a, b))


@source("diff_n2n_avg16_n400", means="PSNR (dB) Noise2Noise (800 shots) minus 16-shot-average target (6800 shots), both with 400 scenes, sigma 25, 3-seed means")
def diff_n2n_avg16_n400():
    return _psnr("n2n", 25, 400) - _psnr("n2c_avg16", 25, 400)


@source("p_sc400_n2n_avg16", means="p-value, paired t-test over 3 seeds (same 400 scenes, shot-0 noise, init): n2n (800 shots) vs 16-shot-average (6800 shots) PSNR, sigma 25")
def p_sc400_n2n_avg16():
    return paired_t_p(*_at("n2n", "n2c_avg16", 25, 400))


@source("cilo_sc400_n2n_avg16", means="95% t-interval, low end, paired by seed: PSNR (dB) n2n minus 16-shot-average, same 400 scenes, sigma 25")
def cilo_sc400_n2n_avg16():
    return t_ci95_low(*_at("n2n", "n2c_avg16", 25, 400))


@source("cihi_sc400_n2n_avg16", means="95% t-interval, high end, paired by seed: PSNR (dB) n2n minus 16-shot-average, same 400 scenes, sigma 25")
def cihi_sc400_n2n_avg16():
    return t_ci95_high(*_at("n2n", "n2c_avg16", 25, 400))


@source("ptost_sc400_n2n_avg16", means="p-value, equivalence (TOST, paired by seed, margin 0.2 dB): n2n vs 16-shot-average PSNR, same 400 scenes, sigma 25")
def ptost_sc400_n2n_avg16():
    return _tost(_at("n2n", "n2c_avg16", 25, 400))


@source("diff_scenes400_6400_n2n", means="Noise2Noise, sigma 25: PSNR (dB) at 400 scenes minus at 6400 scenes, 3-seed means")
def diff_scenes400_6400_n2n():
    return _psnr("n2n", 25, 400) - _psnr("n2n", 25, 6400)


def _per_image_seed_mean(method, scenes):
    """PSNR of each test image, averaged over the training seeds, for one sigma-25 setting."""
    import numpy as np  # the per-image scores are binary .npz files, which `load` cannot parse
    runs = [np.load(f"results/per_image/{method}_s25_n{scenes}_r{s}.npz")["psnr"] for s in _cfg()["seeds"]]
    return [sum(float(v) for v in vals) / len(vals) for vals in zip(*runs)]


@source("nimg_n2n100_gt_n2s13600", means="number of test images on which the seed-averaged PSNR of Noise2Noise at 100 scenes exceeds that of the blind spot at 13600 scenes, sigma 25")
def nimg_n2n100_gt_n2s13600():
    a, b = _per_image_seed_mean("n2n", 100), _per_image_seed_mean("n2s", 13600)
    assert len(a) == len(b) == _runs("n2n", 25, 100)[0]["n_test"]
    return sum(x > y for x, y in zip(a, b))


@source("range_budget_multi_max", means="largest, over n2n, 4-shot and 16-shot average, of the max-minus-min 3-seed mean PSNR (dB) of one strategy across budgets 1700, 6800, 13600 shots, sigma 25")
def range_budget_multi_max():
    out = []
    for m in _MULTI:
        ms = [_psnr_b(m, b) for b in _cfg()["e3_shots"]["shots"]]
        out.append(max(ms) - min(ms))
    return max(out)


@source("ptost_s25_n2s_nlm", means="p-value, equivalence (TOST, margin 0.2 dB, one-sample): blind spot (1600 scenes, 3 seeds) vs the single non-local means PSNR, sigma 25")
def ptost_s25_n2s_nlm():
    return _tost(_cls("n2s", "nlm", 25))


@source("sqrt_avg_k_small", means="square root of the smaller K of the averaged targets: the factor that divides sigma for the 4-shot average")
def sqrt_avg_k_small():
    import math
    return math.sqrt(min(_avg_ks()))


@source("sqrt_avg_k_large", means="square root of the larger K of the averaged targets: the factor that divides sigma for the 16-shot average")
def sqrt_avg_k_large():
    import math
    return math.sqrt(max(_avg_ks()))
