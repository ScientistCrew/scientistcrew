"""Run every learned configuration in config.json (E1 noise levels, E2 scene counts, E3 shot budgets), 3 seeds each.

  python run_all.py --gpus 0 1 2 --per-gpu 2
Skips runs already in results/runs.jsonl. The qualitative setting saves test outputs for the figure.
"""
import argparse, json, queue, subprocess, sys, threading
from pathlib import Path

HERE = Path(__file__).resolve().parent
CFG = json.loads((HERE / "config.json").read_text())
SHOTS_PER_SCENE = lambda m: {"n2c": 1, "n2n": 2, "n2s": 1}.get(m) or int(m[len("n2c_avg"):]) + 1


def jobs():
    want = []
    for s in CFG["seeds"]:
        for sg in CFG["e1_noise"]["sigmas"]:
            for m in CFG["methods"]:
                want.append((m, sg, CFG["e1_noise"]["scenes"], s))
        for n in CFG["e2_scenes"]["scenes"]:
            for m in CFG["methods"]:
                want.append((m, CFG["e2_scenes"]["sigma"], n, s))
        for b in CFG["e3_shots"]["shots"]:
            for m in CFG["e3_shots"]["strategies"]:
                want.append((m, CFG["e3_shots"]["sigma"], b // SHOTS_PER_SCENE(m), s))
    seen, out = set(), []
    rf = HERE.parent / "results" / "runs.jsonl"
    done = {json.loads(l)["run"] for l in rf.read_text().splitlines() if l.strip()} if rf.exists() else set()
    for m, sg, n, s in want:
        name = f"{m}_s{sg}_n{n}_r{s}"
        if name not in seen and name not in done:
            seen.add(name)
            out.append((m, sg, n, s))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gpus", type=int, nargs="+", default=[0])
    ap.add_argument("--per-gpu", type=int, default=1)
    a = ap.parse_args()
    q = queue.Queue()
    for j in jobs():
        q.put(j)
    logs = HERE.parent / "logs"
    logs.mkdir(exist_ok=True)
    ql = CFG["qualitative"]

    def worker(gpu):
        while True:
            try:
                m, sg, n, s = q.get_nowait()
            except queue.Empty:
                return
            cmd = [sys.executable, str(HERE / "train.py"), "--method", m, "--sigma", str(sg), "--scenes", str(n),
                   "--seed", str(s), "--gpu", str(gpu)]
            if (sg, n, s) == (ql["sigma"], ql["scenes"], ql["seed"]):
                cmd.append("--save-pred")
            with open(logs / f"{m}_s{sg}_n{n}_r{s}.log", "w") as fh:
                r = subprocess.run(cmd, stdout=fh, stderr=subprocess.STDOUT)
            print(f"{m} s{sg} n{n} r{s} gpu{gpu} exit {r.returncode}", flush=True)

    ts = [threading.Thread(target=worker, args=(g,)) for g in a.gpus for _ in range(a.per_gpu)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()


if __name__ == "__main__":
    main()
