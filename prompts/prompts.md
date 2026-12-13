# Prompts to paste

They work in Claude Code, ApexClaw, or any agent that can run Python in this folder.

**Setup (ApexClaw only).** Create a workspace, then paste:

> Clone https://github.com/mayankkejriwal/ai-scientist-labs into this workspace and go into the folder. Read AGENTS.md and follow it. Then run
> `python3 lab.py team` and tell me my team number.

**Lab 0**

> Read AGENTS.md and memos/0-reproduce.md and do the task. Run the verifier on your best packing and tell me the sum.

**Lab 1**

> Read AGENTS.md and memos/1-discover.md and do the task. Show me your answers before you submit them.

**Lab 2** (write down your own guesses first, then paste)

> Read AGENTS.md and memos/2-audit.md and do the task. Show me your answers before you submit them.

# A prompt that makes an agent a better scientist

Try Lab 1 again under a new team number (`python3 lab.py team --team 1234`) with this added, and compare the scores.

> Before you measure anything, write down at least three rival explanations for what you might see, including faults in
> the setup. Choose the order of the runs so that each explanation predicts something different. Repeat at least
> one condition early and late. After measuring, list what your design cannot tell apart, and let that set your
> probabilities.

# A prompt for auditing any AI-written paper

> You are auditing a paper written by an AI system. You have the paper and the run record. For each claim, find the line
> of code, log or data that would have to be true for the claim to hold, and quote it. Check in particular: where the
> data came from; whether test data influenced any choice; how many runs were made and how many were reported; whether
> the metric changed after results were seen; whether baselines were tuned as hard as the method. Mark each claim
> supported, contradicted, or not checkable. "Not checkable" is a finding, so report it.
