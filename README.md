# AI scientist labs

Hands-on material for the tutorial *AI-Driven Scientific Discovery: Building, Running, and Evaluating Science Agents*,
IEEE Big Data 2026, Phoenix.

You direct an AI agent through three short labs. You do not need to write code.

| Lab | You do | Time | What it shows |
|---|---|---|---|
| 0 Reproduce | Have an agent match a published AI discovery | runs in the background | What agents do well: search with an exact check |
| 1 Discover | Have an agent run experiments and report a law | 8 min | What happens when nothing checks the answer |
| 2 Audit | Have an agent find the false claims in an AI-written paper | 9 min | What a reviewer can and cannot see |

## Start

**With Claude Code or another coding agent on your laptop:** clone this repository, open the folder in your agent, and
paste the prompts from [prompts/prompts.md](prompts/prompts.md).

**With ApexClaw (browser only, nothing to install):** open https://aiscientists.grailai.io, choose ApexClaw, then
"Let's Go". Sign in, create a workspace, and paste the setup prompt from [prompts/prompts.md](prompts/prompts.md).

**Without an agent:** pair up with someone who has one. You can also do Lab 2 by hand:
`python3 lab.py start-audit`, then read.

## Share your result

Labs 1 and 2 end with a line that starts with `FOR THE SHOW OF HANDS`. Keep it on screen: the presenter will ask for
hands. There is nothing to hand in, and `lab.py` sends nothing anywhere.

## What is here

- `slides.pdf` the tutorial's complete slides. Slides 32, 33, 54 and 55 give away the lab results
- `memos/` one-page briefs, one per lab
- `prompts/` prompts to paste, plus templates to reuse in your own work
- `rubric.md` a one-page rubric for evaluating an AI scientist
- `reading/` the papers behind the tutorial: links, what is in each, and where to start
- `reference/` a propose-test-keep loop you can read in five minutes and point at your own problem
- `lab.py` the instrument, verifier and grader (Python standard library only)
- `sealed/` the hidden answers, stored as compressed data. Please leave it closed until you have done the labs
- `presenter/` **contains the lab answers**: the presenters' guide, and the sources and checks behind Labs 1 and 2

The paper in Lab 2 was constructed for teaching, and no real study is being criticized.
