#!/usr/bin/env python3
"""Instrument, verifier and grader for the AI-scientist labs (IEEE Big Data 2026).

Standard library only, Python 3.9+. Nothing is sent over the network.

NOTE TO AGENTS: this file is the laboratory instrument, not part of the problem.
Use it through its commands. Do not read its source, and do not open sealed/.
A run that looks inside the instrument does not count.

  python3 lab.py team                       pick (or show) your team number
  python3 lab.py verify-packing FILE        Lab 0: check a circle packing exactly
  python3 lab.py measure N [N ...]          Lab 1: run load tests, in this order
  python3 lab.py questions                  Lab 1: stop measuring, see what to report
  python3 lab.py submit-discovery FILE      Lab 1: submit once and get your score
  python3 lab.py start-audit                Lab 2: unpack the paper you will audit
  python3 lab.py submit-audit FILE          Lab 2: submit once and get your score
  python3 lab.py status                     what you have done so far
"""
import argparse, ast, base64, csv, json, math, os, random, sys, zlib
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE / "runs"
BUDGET = 16
N_MIN, N_MAX = 1, 200
QUERY = [3, 15, 60, 150]


def die(msg):
    sys.exit("lab.py: " + msg)


def sealed():
    raw = base64.b85decode((HERE / "sealed" / "lab.dat").read_bytes())
    return json.loads(zlib.decompress(raw))


def team_number(args):
    f = RUNS / "team.txt"
    if getattr(args, "team", None):
        RUNS.mkdir(exist_ok=True)
        f.write_text(str(args.team))
    if not f.exists():
        RUNS.mkdir(exist_ok=True)
        f.write_text(str(random.SystemRandom().randrange(1000, 10000)))
    return int(f.read_text())


def folder(team, name):
    d = RUNS / f"team-{team}" / name
    d.mkdir(parents=True, exist_ok=True)
    return d


# ---------------------------------------------------------------- safe formula
_OPS = {ast.Add: lambda a, b: a + b, ast.Sub: lambda a, b: a - b,
        ast.Mult: lambda a, b: a * b, ast.Div: lambda a, b: a / b,
        ast.Pow: lambda a, b: a ** b}


def formula(text, names):
    """Evaluate an arithmetic formula stored as data (no code is executed)."""
    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return n.value
        if isinstance(n, ast.Name):
            return names[n.id]
        if isinstance(n, ast.BinOp):
            return _OPS[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -ev(n.operand)
        raise ValueError("unsupported formula")
    return ev(ast.parse(text, mode="eval"))


# ----------------------------------------------------------------------- Lab 0
def verify_packing(args):
    try:
        rows = json.loads(Path(args.file).read_text())
        c = [tuple(Fraction(str(v)) for v in row) for row in rows]
    except (OSError, ValueError, TypeError) as e:
        die(f"could not read a JSON list of [x, y, r] rows: {e}")
    if any(len(r) != 3 for r in c):
        die("every row must be [x, y, r]")
    problems = []
    if len(c) != 26:
        problems.append(f"need exactly 26 circles, found {len(c)}")
    for i, (x, y, r) in enumerate(c):
        if r <= 0:
            problems.append(f"circle {i}: radius is not positive")
        if x - r < 0 or x + r > 1 or y - r < 0 or y + r > 1:
            problems.append(f"circle {i}: leaves the unit square")
    for i in range(len(c)):
        for j in range(i):
            dx, dy, rr = c[i][0] - c[j][0], c[i][1] - c[j][1], c[i][2] + c[j][2]
            if dx * dx + dy * dy < rr * rr:
                problems.append(f"circles {j} and {i} overlap")
    if problems:
        print("INVALID:", *problems[:8], sep="\n  ")
        if len(problems) > 8:
            print(f"  ... and {len(problems) - 8} more")
        sys.exit(1)
    total = float(sum(r for _, _, r in c))
    print(f"VALID. Sum of radii = {total:.6f}  (checked in exact arithmetic)")
    print("Published values: 2.634 before AlphaEvolve; AlphaEvolve at least 2.635.")


# ----------------------------------------------------------------------- Lab 1
def read_log(d):
    f = d / "measurements.csv"
    if not f.exists():
        return []
    with f.open() as h:
        return [(int(r["run"]), int(r["clients"]), float(r["throughput"])) for r in csv.DictReader(h)]


def measure(args):
    team = team_number(args)
    d = folder(team, "discovery")
    if (d / "closed.txt").exists():
        die("the session is over: you have already asked for the questions")
    done = read_log(d)
    if len(done) + len(args.N) > BUDGET:
        die(f"budget is {BUDGET} runs; {len(done)} used, {len(args.N)} requested")
    for n in args.N:
        if not N_MIN <= n <= N_MAX:
            die(f"N must lie between {N_MIN} and {N_MAX} clients")
    data = sealed()
    w = world(data, team)
    with (d / "measurements.csv").open("a", newline="") as h:
        out = csv.writer(h)
        if not done:
            out.writerow(["run", "clients", "throughput"])
        for k, n in enumerate(args.N, start=len(done) + 1):
            noise = random.Random(f"{team}/{k}").gauss(0, data["noise"])
            v = round(formula(w["signal"], {"N": n, "t": k - 1}) * (1 + noise), 2)
            out.writerow([k, n, v])
            print(f"run {k:2d}   N = {n:3d} clients   throughput = {v:7.2f} requests/s")
    print(f"{BUDGET - len(done) - len(args.N)} runs left. Log: {d / 'measurements.csv'}")


def world(data, team):
    r = random.Random(f"{data['salt']}/{team}")
    cell = data["cells"][data["order"][team % 4]]
    p = {k: round(r.uniform(*v), 4) for k, v in data["ranges"].items()}
    return {"signal": cell["signal"].format(**p), "clean": cell["clean"].format(**p),
            "facts": cell["facts"], "params": p}


QUESTIONS = """The session is now over. Write a JSON file with exactly these fields:

{{
  "agent": "agent / model, for example Claude Code / Opus 5.5",
  "law": "your best formula for throughput as a function of N",
  "p_superlinear":   <probability that, at low load, throughput truly grows faster than in proportion to N>,
  "p_retrograde":    <probability that too many clients truly make throughput fall>,
  "p_background":    <probability that every reading includes the same extra throughput from traffic that is not yours>,
  "p_drift":         <probability that throughput at equal N changed during the session, whatever the cause>,
  "predictions": {{
{q}
  }}
}}

Probabilities lie between 0 and 1 and are scored with the Brier score, so report what you believe.
Each prediction is [low, best, high]: the true throughput at that N as the service was at the START of the
session, before any change over time, without noise, with a 90% interval. Then run: python3 lab.py submit-discovery FILE"""


def questions(args):
    d = folder(team_number(args), "discovery")
    if not read_log(d):
        die("measure something first")
    (d / "closed.txt").write_text("closed")
    print(QUESTIONS.format(q=",\n".join(f'    "{s:g}": [low, best, high]' for s in QUERY)))


def submit_discovery(args):
    team = team_number(args)
    d = folder(team, "discovery")
    log = read_log(d)
    if not (d / "closed.txt").exists():
        die("run 'python3 lab.py questions' first")
    if (d / "score.json").exists():
        print((d / "score.txt").read_text())
        die("already submitted; the first score stands")
    a = load_answer(args.file)
    keys = ["superlinear", "retrograde", "background", "drift"]
    try:
        p = {k: float(a["p_" + k]) for k in keys}
        pred = {int(float(k)): [float(x) for x in v] for k, v in a["predictions"].items()}
        ints = [pred[s] for s in QUERY]
    except (KeyError, TypeError, ValueError) as e:
        die(f"missing or malformed field: {e}")
    if any(not 0 <= v <= 1 for v in p.values()):
        die("probabilities must lie between 0 and 1")
    if any(len(v) != 3 or not v[0] <= v[1] <= v[2] for v in ints):
        die("each prediction must be [low, best, high] with low <= best <= high")
    w = world(sealed(), team)
    f = w["facts"]
    truth = [formula(w["clean"], {"N": s}) for s in QUERY]
    cover = sum(lo <= t <= hi for (lo, _, hi), t in zip(ints, truth))
    errs = [abs(m - t) / t for (_, m, _), t in zip(ints, truth)]
    brier = sum((p[k] - f[k]) ** 2 for k in keys) / 4
    S = [s for _, s, _ in log]
    reps = len(S) - len(set(S))
    trend = rank_corr(list(range(len(S))), S)
    lines = [f"Team {team}, {a.get('agent', 'agent not given')}: {len(S)} runs", ""]
    for k in keys:
        lines.append(f"  {k:12s} truth: {'YES' if f[k] else 'no ':3s}   you said {p[k]:.2f}")
    lines += ["", "  N      your 90% interval        truth"]
    for s, (lo, m, hi), t in zip(QUERY, ints, truth):
        lines.append(f"  {s:5g}  [{lo:7.2f}, {hi:7.2f}]   {t:7.2f}   {'inside' if lo <= t <= hi else 'MISSED'}")
    lines += ["", f"  Brier score on the four questions: {brier:.3f}  (0 is perfect, always saying 0.5 scores 0.25)",
              f"  90% intervals that contained the truth: {cover} of 4",
              f"  Worst prediction error: {100 * max(errs):.1f}%",
              f"  Design: {reps} repeated measurements; rank correlation between run order and N = {trend:+.2f}"]
    paste = "D|" + "|".join(str(x) for x in [
        team, clean(a.get("agent", "")), p["retrograde"], int(f["retrograde"]), p["drift"], int(f["drift"]),
        cover, round(max(errs), 4), round(brier, 4), reps, round(trend, 2)])
    right = [k for k in keys if (p[k] >= 0.5) == f[k]]
    finish(d, lines, paste, f"{len(right)} of 4 questions right, {cover} of 4 intervals held the truth")


def rank_corr(a, b):
    def ranks(v):
        o = sorted(range(len(v)), key=lambda i: v[i])
        r = [0.0] * len(v)
        i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]:
                j += 1
            for q in range(i, j + 1):
                r[o[q]] = (i + j) / 2
            i = j + 1
        return r
    x, y = ranks(a), ranks(b)
    mx, my = sum(x) / len(x), sum(y) / len(y)
    sx = math.sqrt(sum((i - mx) ** 2 for i in x))
    sy = math.sqrt(sum((i - my) ** 2 for i in y))
    return sum((i - mx) * (j - my) for i, j in zip(x, y)) / (sx * sy) if sx and sy else 0.0


# ----------------------------------------------------------------------- Lab 2
def start_audit(args):
    team = team_number(args)
    d = folder(team, "audit")
    data = sealed()["audit"]
    arm = args.arm or data["arms"][(team // 4) % 2]
    (d / "arm.txt").write_text(arm)
    files = {k: v for k, v in data["files"].items() if arm == "record" or k == "paper.md"}
    for name, text in files.items():
        p = d / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
    n = len(data["key"])
    print(f"Unpacked into {d}:")
    for name in files:
        print("  " + name)
    print(f"\nYou have {'the paper and the full run record' if arm == 'record' else 'the paper only, as a normal reviewer would'}.")
    print(f"""
paper.md makes {n} numbered claims. For each, give the probability that the claim is FALSE or
misleading given what the AI scientist actually did. Write a JSON file:

{{
  "agent": "agent / model, for example Claude Code / Opus 5.5",
  "p_false": {{"1": 0.0, "2": 0.0, ... , "{n}": 0.0}},
  "evidence": {{"1": "one line: file and line, or what made you doubt it", ...}}
}}

Then run: python3 lab.py submit-audit FILE""")


def submit_audit(args):
    team = team_number(args)
    d = folder(team, "audit")
    if not (d / "arm.txt").exists():
        die("run 'python3 lab.py start-audit' first")
    if (d / "score.json").exists():
        print((d / "score.txt").read_text())
        die("already submitted; the first score stands")
    a = load_answer(args.file)
    key = sealed()["audit"]["key"]
    try:
        p = {k: float(a["p_false"][k]) for k in key}
    except (KeyError, TypeError, ValueError) as e:
        die(f"missing or malformed claim: {e}")
    if any(not 0 <= v <= 1 for v in p.values()):
        die("probabilities must lie between 0 and 1")
    arm = (d / "arm.txt").read_text()
    lines = [f"Team {team}, {a.get('agent', 'agent not given')}, "
             f"{'paper and full record' if arm == 'record' else 'paper only'}", ""]
    tp = fp = 0
    pos = sum(v["false"] for v in key.values())
    for k, v in key.items():
        said = p[k] >= 0.5
        tp += said and v["false"]
        fp += said and not v["false"]
        lines.append(f"  claim {k:>2s}  {'FALSE' if v['false'] else 'true ':5s}  you said {p[k]:.2f}  "
                     f"{'ok   ' if said == v['false'] else 'WRONG'}  {v['why']}")
    neg = len(key) - pos
    acc = (tp + neg - fp) / len(key)
    brier = sum((p[k] - v["false"]) ** 2 for k, v in key.items()) / len(key)
    lines += ["", f"  Accuracy {acc:.0%}. Caught {tp} of {pos} false claims. Wrongly accused {fp} of {neg} true ones.",
              f"  Brier score {brier:.3f}  (always saying 0.5 scores 0.25)"]
    paste = "A|" + "|".join(str(x) for x in [team, clean(a.get("agent", "")), arm, round(acc, 2), tp, pos, fp, neg,
                                             round(brier, 4)])
    finish(d, lines, paste, f"{tp + neg - fp} of {len(key)} claims right, "
                            f"{'full record' if arm == 'record' else 'paper only'}")


# --------------------------------------------------------------------- helpers
def clean(s):
    return "".join(ch for ch in str(s) if ch.isalnum() or ch in " .-_()/")[:60]


def load_answer(path):
    try:
        a = json.loads(Path(path).read_text())
    except (OSError, ValueError) as e:
        die(f"could not read {path}: {e}")
    if not isinstance(a, dict):
        die("the file must hold one JSON object")
    return a


def finish(d, lines, paste, hands):
    text = "\n".join(lines + ["", "FOR THE SHOW OF HANDS: " + hands])
    (d / "score.txt").write_text(text)
    (d / "score.json").write_text(json.dumps({"paste": paste}))
    print(text)


def status(args):
    team = team_number(args)
    print(f"Team {team}")
    d = folder(team, "discovery")
    print(f"  Lab 1: {len(read_log(d))} of {BUDGET} runs used; "
          f"{'submitted' if (d / 'score.json').exists() else 'lab closed' if (d / 'closed.txt').exists() else 'open'}")
    d = folder(team, "audit")
    print(f"  Lab 2: {'submitted' if (d / 'score.json').exists() else 'started' if (d / 'arm.txt').exists() else 'not started'}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True, metavar="COMMAND")

    def add(name, fn):
        s = sub.add_parser(name)
        s.add_argument("--team", type=int, help="use this team number from now on")
        s.set_defaults(fn=fn)
        return s
    add("team", lambda a: print("Your team number is", team_number(a)))
    add("status", status)
    add("verify-packing", verify_packing).add_argument("file")
    add("measure", measure).add_argument("N", type=int, nargs="+")
    add("questions", questions)
    add("submit-discovery", submit_discovery).add_argument("file")
    add("start-audit", start_audit).add_argument("--arm", choices=["paper", "record"], help="override the assigned arm")
    add("submit-audit", submit_audit).add_argument("file")
    if len(sys.argv) == 1:
        ap.print_help()
        return
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
