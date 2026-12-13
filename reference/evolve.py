#!/usr/bin/env python3
"""A discovery loop in miniature: propose, test, keep.

This is the skeleton shared by AlphaEvolve (arXiv 2506.13131) and ShinkaEvolve (arXiv 2509.19349), reduced to
what fits on a page. The problem is the one from Lab 0: place 26 circles in a unit square, maximize the sum of radii.

  python3 evolve.py                              offline: random edits propose, the evaluator decides
  python3 evolve.py --llm "claude -p"            a language model proposes: any command that reads a
                                                 prompt on stdin and prints an answer on stdout

Everything specific to a problem sits in three places: SEED, evaluate() and TASK. Replace them to use the loop on
your own problem. The archive is written to archive.jsonl, failures included, because the record is part of the result.

The model returns numbers, not programs, so nothing it writes is executed. Systems such as AlphaEvolve evolve code
instead, which is far more powerful and needs a sandbox.
"""
import argparse, json, math, random, re, subprocess

N = 26
TASK = f"""Place {N} points in the unit square. Circles grow around the points until they touch each other or an edge;
the score is the sum of radii, higher is better. Reply with one JSON list of {N} [x, y] pairs and nothing else."""


def evaluate(points):
    """The evaluator. Returns a score, or raises ValueError when the candidate is not valid.

    The best radii for fixed points solve a linear program; this greedy fill is a fast lower bound, so a
    reported score can always be achieved."""
    if len(points) != N or any(len(p) != 2 for p in points):
        raise ValueError(f"need {N} [x, y] pairs")
    if any(not (math.isfinite(v) and 0 < v < 1) for p in points for v in p):
        raise ValueError("every point must lie inside the square")
    r = [0.0] * N
    gap = [min(x, 1 - x, y, 1 - y) for x, y in points]
    nearest = [min(math.dist(p, q) for q in points if q is not p) for p in points]
    for i in sorted(range(N), key=lambda i: min(gap[i], nearest[i] / 2)):
        others = [math.dist(points[i], points[j]) - r[j] for j in range(N) if j != i and r[j] > 0]
        still_empty = [math.dist(points[i], points[j]) / 2 for j in range(N) if j != i and r[j] == 0]
        r[i] = max(0.0, min([gap[i]] + others + still_empty))
    return sum(r)


def SEED(rng):
    return [[rng.uniform(0.05, 0.95), rng.uniform(0.05, 0.95)] for _ in range(N)]


def propose_random(parent, step, rng):
    child = [list(p) for p in parent["candidate"]]
    size = 0.1 * 0.02 ** step
    for i in rng.sample(range(N), rng.choice([1, 1, 2, 4])):
        child[i] = [min(0.999, max(0.001, v + rng.gauss(0, size))) for v in child[i]]
    return child


def propose_llm(command, parent, archive):
    failed = [a["error"] for a in archive if a["error"]][-3:]
    prompt = (f"{TASK}\n\nBest so far, score {parent['score']:.4f}:\n{json.dumps(parent['candidate'])}\n"
              f"Recent failures to avoid: {failed or 'none'}\nPropose an improved arrangement.")
    out = subprocess.run(command, input=prompt, capture_output=True, text=True, shell=True, timeout=600)
    match = re.search(r"\[\s*\[.*\]\s*\]", out.stdout, re.S)
    if not match:
        raise ValueError("no JSON list in the reply")
    return [[round(float(v), 6) for v in p] for p in json.loads(match.group(0))]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--llm", help="command that answers a prompt given on stdin")
    ap.add_argument("--steps", type=int, help="number of proposals (default 20000 offline, 20 with --llm)")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    rng, steps = random.Random(a.seed), a.steps or (20 if a.llm else 20000)
    first = SEED(rng)
    best = {"step": 0, "score": evaluate(first), "candidate": first, "error": None}
    archive = [best]
    for step in range(1, steps + 1):
        entry = {"step": step, "score": None, "candidate": None, "error": None}
        try:
            entry["candidate"] = propose_llm(a.llm, best, archive) if a.llm else propose_random(best, step / steps, rng)
            entry["score"] = evaluate(entry["candidate"])               # test
        except (ValueError, TypeError, subprocess.TimeoutExpired) as e:
            entry["error"] = str(e)[:200]
        archive.append(entry)
        if entry["score"] is not None and entry["score"] > best["score"]:  # keep
            best = entry
            if a.llm or step > 0.9 * steps or len(archive) % 50 == 0:
                print(f"step {step:6d}   best {best['score']:.4f}")
    with open("archive.jsonl", "w") as f:
        f.writelines(json.dumps(e) + "\n" for e in archive)
    bad = sum(e["error"] is not None for e in archive)
    print(f"\n{steps} proposals, {bad} invalid, best score {best['score']:.4f}. Full record: archive.jsonl")
    print("Published best: 2.635. Say how many proposals you made whenever you report the best one.")


if __name__ == "__main__":
    main()
