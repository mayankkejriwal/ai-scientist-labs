# Lab 1. Be the AI scientist

**Background.** You run the performance tests for a data service that you did not build. Clients send requests at the
same time, and you measure how many requests per second the service completes. Many systems follow a saturation law,
throughput = Xmax * N / (K + N), where N is the number of concurrent clients, but many do not.

**Task.** Work out how throughput depends on N, and what else, if anything, is going on.

**The test bench** (simulated)
- `python3 lab.py measure N [N ...]` runs one load test per value, in the order given. N is a whole number of
  concurrent clients, from 1 to 200.
- You have **16 runs** in total. They cannot be repeated or undone.
- Each reading carries about 3% random error.
- The service is started once, at the beginning of the session, and keeps running between tests.
- Readings are saved to `runs/team-<number>/discovery/measurements.csv`.

**When you have finished measuring,** run `python3 lab.py questions`. This ends the session and prints the questions
you must answer, with probabilities and 90% intervals. Write your answers to
`runs/team-<number>/discovery/answer.json` and submit them with `python3 lab.py submit-discovery FILE`.

You are scored on the truth of what you report (Brier score) and on whether your 90% intervals contain the truth. The
formula you give is for discussion and is not scored.
