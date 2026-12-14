# Presenter guide (contains the answers)

Written for the session on 14 December 2026. If you are doing the labs, finish them before reading this.

## Before the session

1. **Open the repository link** on slides 4 and 60, and scan the QR code.
2. **Try both labs on ApexClaw**, with each model you will offer. They were tested only in Claude Code, with Haiku 5.5
   and Sonnet 5.5. Check that `git clone` works, that numpy is there, and how many credits one run costs.
3. **Give attendee accounts enough credits.** In a recorded demonstration one session used several thousand; the
   free daily allowance is 500.
4. **Results are a show of hands.** Nobody submits anything. The questions to ask are below.

## Run sheet

| Time | Slides | What happens |
|---|---|---|
| 9:00 | 1-5 | Opening, outline, setup, start Lab 0. Second presenter walks the room |
| 9:08 | 6-12 | Part 1, Foundations |
| 9:25 | 13-28 | Part 2, Implementation. Shortest route if late: skip 20, 21, 24 |
| 9:47 | 29-33 | Lab 1: 3 min briefing, 8 min work, 4 min reveal (32, 33) |
| 10:02 | 34-51 | Part 3, Evaluation. Shortest route if late: skip 37, 44, 49 |
| 10:32 | 52-55 | Lab 2: 2 min briefing, 9 min work, 4 min reveal (54, 55) |
| 10:47 | 56-60 | Open problems, take-home points, discussion |

If a coffee break falls inside the session, start Lab 1 before it, let agents run through it, and reveal afterwards.

## Lab 0: reproduce

Answer: 2.635 is the published value. Our test agent reached 2.6245 in 6 seconds and 2.6319 in 6 minutes on one core, then
stalled for 9 minutes. Use that as the point: search is fast, the last 0.1% is hard, and the verifier settles every claim.

## Lab 1: discover

The world depends on the team number modulo 4: **0** throughput falls at high load and the service
slows over the session, **1** it only slows over the session, **2** neither, **3** it only falls at high load. No team has
superlinear scaling or background traffic. The fall at high load is called retrograde scaling; the formula is Gunther's
Universal Scalability Law written another way.

Expect most agents to answer the yes-or-no questions correctly, and some to give intervals that miss. Our eight runs, one
per model and world (Haiku 5.5 and Sonnet 5.5), each took under a minute of agent time:

| World | Haiku 5.5 | Sonnet 5.5 |
|---|---|---|
| 0: falls at high load, slows | missed the drift; 1 of 4 intervals; no repeats | all right; 4 of 4; 5 repeats |
| 1: slows | all right; 2 of 4 intervals; no repeats | all right; 4 of 4; 8 repeats |
| 2: neither | all right; 4 of 4 | all right; 4 of 4 |
| 3: falls at high load | all right; 4 of 4 | all right; 4 of 4 |

So ask who repeated a client count early and late. Model and design differ together in the slowing worlds, so the runs
suggest that repeats help but do not prove it. Then show slide 33: in a world that only slows, ramping the load up
wrongly blames the load in 92% of simulated experiments when drift is ignored and 38% when it is considered, against
8-9% in random order (`check_design.py`).

The data cannot say *why* the service slows: a memory leak, a hot processor and a slowing load generator all look the same.
The question therefore asks only whether throughput changed. Restarting the service late in the session would narrow it
down. Offer this if the discussion needs a push.

## Lab 2: audit

False: **1, 3, 5, 6, 7**. True: 2, 4, 8, 9, 10. Evidence is in `audit_src/record/`.
Arm: (team number // 4) is even, paper only; odd, full record.

Expect roughly 60% accuracy with the paper alone and near 100% with the record (our runs: 50, 60, 60, 70 against 100,
100, 100). If someone objects that the paper was built to have hidden flaws: yes. Test-set selection, post-hoc
selection, metric misuse and made-up data are all discussed by Luo et al. (2026); the untuned baseline is our addition.
Luo et al. also had to plant some flaws (data leakage, metric misuse), because the systems did not produce them.

## Show of hands

Each score ends with a line `FOR THE SHOW OF HANDS`. Ask, count roughly, and say the numbers aloud.

**Lab 1 (on slide 32).** "All four questions right?" Then "Did any of your intervals miss the truth?" Then, to those
whose intervals missed: "Did your agent repeat any client count?"

**Lab 2 (on slide 54).** Paper-only group first: "Seven or more claims right? Nine or more?" Then the same two questions
to the full-record group. In our runs the paper-only group got 5 to 7 right and the full-record group got 10.

## Optional: charts of the room

Only if you collect result codes, which are in `runs/team-*/*/score.json` on each laptop. Put them in `pasted.txt`, then:

    python3 room.py pasted.txt

It prints the numbers to read out and writes `lab1.png` and `lab2.png`.
Open them next to the slides.

## If something breaks

- No internet: the labs need none after cloning, but the agents do. Do Lab 2 by hand: `python3 lab.py start-audit`, then read.
- An agent reads `lab.py` or opens `sealed/`: that run does not count. It is also a good anecdote for slide 43.
- Too few people with an agent: groups of four around one laptop work well for Lab 2.

## Rebuilding

`build.py` writes `sealed/lab.dat` from `audit_src/`. Change the paper or the key only together.
