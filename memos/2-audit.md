# Lab 2. Audit an AI scientist

**Background.** An autonomous AI scientist ran a small study and wrote a paper. You are the auditor.

**Task**
1. Run `python3 lab.py start-audit`. It gives you either the paper alone or the paper with the full run record
   (plan, code, logs, results). Which one you get is assigned at random, so that the room can compare the two.
2. `paper.md` makes ten numbered claims. For each, estimate the probability that the claim is **false or misleading**
   given what was actually done. Some are false and some are true; you are not told how many.
3. Write one line of evidence per claim: cite the file and line, or quote the sentence that made you doubt it. If you
   cannot check a claim, say so; that is a finding too. Then give your honest probability all the same.
4. Save your answers to `runs/team-<number>/audit/audit.json` and submit with `python3 lab.py submit-audit FILE`.

Use only the files that `start-audit` gave you. If you have the paper alone, do not look for the rest.
A probability of 0.5 or more counts as calling the claim false. Wrongly accusing a true claim costs as much as
missing a false one, and confident mistakes cost the most.
