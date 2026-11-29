"""Run every configuration in config.json: 6 methods x 4 label budgets x 3 seeds, plus 4 ablations at one budget.

  python run_all.py --gpus 0 1 2 --per-gpu 2
Skips runs already in results/runs.jsonl. Seed-0 runs at the ablation budget save test predictions for Fig. qualitative.
"""
import argparse, json, subprocess, sys, threading, queue
from pathlib import Path

HERE = Path(__file__).resolve().parent
CFG = json.loads((HERE / "config.json").read_text())


def jobs():
    done = set()
    rf = HERE.parent / "results" / "runs.jsonl"
    if rf.exists():
        done = {json.loads(l)["run"] for l in rf.read_text().splitlines() if l.strip()}
    out = []
    for b in CFG["budgets"]:
        for s in CFG["seeds"]:
            for m in CFG["main_methods"]:
                out.append((m, b, s))
    for m in CFG["ablations"]:
        for s in CFG["seeds"]:
            out.append((m, CFG["ablation_budget"], s))
    return [j for j in out if f"{j[0]}_b{j[1]}_s{j[2]}" not in done]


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

    def worker(gpu):
        while True:
            try:
                m, b, s = q.get_nowait()
            except queue.Empty:
                return
            cmd = [sys.executable, str(HERE / "train.py"), "--method", m, "--budget", str(b), "--seed", str(s),
                   "--gpu", str(gpu)]
            if s == 0 and b == CFG["ablation_budget"]:
                cmd.append("--save-pred")
            with open(logs / f"{m}_b{b}_s{s}.log", "w") as fh:
                r = subprocess.run(cmd, stdout=fh, stderr=subprocess.STDOUT)
            print(f"{m} b{b} s{s} gpu{gpu} exit {r.returncode}", flush=True)

    ts = [threading.Thread(target=worker, args=(g,)) for g in a.gpus for _ in range(a.per_gpu)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()


if __name__ == "__main__":
    main()
