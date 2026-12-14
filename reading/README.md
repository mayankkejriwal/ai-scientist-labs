# Reading list

The papers behind the tutorial. There are links here and no PDFs: the copyright belongs to the authors and publishers.
Links were checked on 12 December 2026. *Preprint* means we know of no peer-reviewed version.

## Start here

Six papers, in this order.

1. **[Hao et al., *Nature* 2026](https://doi.org/10.1038/s41586-025-09922-y)**: what AI does to science as a whole.
2. **[Lu et al., *Nature* 2026](https://doi.org/10.1038/s41586-026-10265-5)**: The AI Scientist, from idea to finished paper.
3. **[Ghareeb et al., *Nature* 2026](https://doi.org/10.1038/s41586-026-10652-y)**: Robin, where laboratory experiments judge the ideas.
4. **[Novikov et al., 2025](https://arxiv.org/abs/2506.13131)**: AlphaEvolve, where a program judges the ideas.
5. **[Luo et al., *PNAS* 2026](https://doi.org/10.1073/pnas.2610214123)**: what the finished paper does not show. *Read it after Lab 2.*
6. **[Smith, 2026](https://arxiv.org/abs/2608.16951)**: does the scientific method help an agent at all? A challenge to everything above.

## How scientists use AI

**Artificial intelligence tools expand scientists' impact but contract science's focus.** Hao, Xu, Li, Evans. *Nature* 649, 2026.
[Paper](https://doi.org/10.1038/s41586-025-09922-y) | [arXiv](https://arxiv.org/abs/2412.07727)
41.3 million papers in six fields, 1980 to 2025. Scientists who use AI publish about three times as many papers and collect
nearly five times the citations, while the range of topics studied narrows by 4.63%. Observational; the authors say
they cannot fully identify cause.

**Science at the Frontier: How Scientists Use ChatGPT.** Liao, Shan, Chatterji. OpenAI working paper, November 2026.
[Summary](https://openai.com/index/science-at-the-frontier/) | [Paper](https://cdn.openai.com/pdf/0e4b2466-0be0-4326-8bf7-117d809e14d2/Science%20at%20the%20Frontier.pdf)
580,186 scientific messages from 1,819 scientists. Reading and writing dominate; requests for end-to-end autonomous research
are 0.4% of messages. Written by OpenAI about its own product and users.

**When AI Meets Science.** Castro-Torres, Giner-Miguelez, Crosas. 2026. *Preprint.*
[arXiv](https://arxiv.org/abs/2605.06033)
Growth of AI-supported research by field and country. Reports a citation premium and higher retraction rates in many fields.

**Is the arXiv Apocalypse upon us?** Contaldi. 2026. *Preprint, single author.*
[arXiv](https://arxiv.org/abs/2610.34449)
Submissions outside computer science have run 17% above trend since December 2025. An AI model did the analysis and the first draft.

**From Automation to Autonomy: A Survey on Large Language Models in Scientific Discovery.** Zheng et al. EMNLP 2025.
[arXiv](https://arxiv.org/abs/2505.13259)
Three levels of autonomy: tool, analyst, scientist. The simplest vocabulary for the field.

## Systems you can study

| System | Who judges the ideas | Paper | Code |
|---|---|---|---|
| The AI Scientist | an AI reviewer, then a workshop's reviewers | [*Nature* 2026](https://doi.org/10.1038/s41586-026-10265-5) | [v1](https://github.com/SakanaAI/AI-Scientist), [v2](https://github.com/SakanaAI/AI-Scientist-v2) |
| The Agentic Scientist | rubric checks at each stage | [arXiv 2610.18933](https://arxiv.org/abs/2610.18933), *preprint* | [v3](https://github.com/SakanaAI/AI-Scientist-v3) |
| ScientistTwo | AI reviewers and benchmarks | [arXiv 2609.19644](https://arxiv.org/abs/2609.19644), *preprint* | [project page](https://scientist-two.github.io/) |
| Co-Scientist | tournaments, then experts and experiments | [*Nature* 2026](https://doi.org/10.1038/s41586-026-10644-y) | closed |
| Robin | cell experiments run by people | [*Nature* 2026](https://doi.org/10.1038/s41586-026-10652-y) | [code](https://github.com/Future-House/robin) |
| Virtual Lab | protein models, then binding assays | [*Nature* 2025](https://doi.org/10.1038/s41586-025-09442-9) | [code](https://github.com/zou-group/virtual-lab) |
| AlphaEvolve | a program that scores each candidate | [arXiv 2506.13131](https://arxiv.org/abs/2506.13131), *white paper* | closed |
| ShinkaEvolve | a program that scores each candidate | [arXiv 2509.19349](https://arxiv.org/abs/2509.19349), ICLR 2026 | [code](https://github.com/SakanaAI/ShinkaEvolve) |
| DiVE (the presenters' group) | a score on held-out data | [arXiv 2611.28420](https://arxiv.org/abs/2611.28420), *preprint* | builds on [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) |
| SparksMatter | simulation only, nothing synthesized | [*npj Comput. Mater.* 2026](https://doi.org/10.1038/s41524-026-02205-8) | [code](https://github.com/lamm-mit/SparksMatter) |
| Zephyrus | a benchmark of weather questions | [arXiv 2510.04017](https://arxiv.org/abs/2510.04017), ICLR 2026 | [code](https://github.com/Rose-STL-Lab/Zephyrus) |

**What to look for**
- *The AI Scientist.* First described in Lu et al. (2024), [The AI Scientist: Towards Fully Automated Open-Ended Scientific
  Discovery](https://arxiv.org/abs/2408.06292), *preprint*. In the 2026 paper, one of
  three submissions passed peer review, at a workshop that accepted 70% of papers. People chose which outputs to submit. The authors judged that none met the bar for the main conference.
- *ScientistTwo.* Reports gains on 86 of 107 problems, at an average cost of $3,765 per paper.
- *Co-Scientist.* Tested on leukemia drugs, liver fibrosis targets and antimicrobial resistance. The authors call the evidence preliminary.
- *Robin.* Proposed ripasudil, a glaucoma drug, for dry macular degeneration. Evidence is from cells, not patients.
- *Virtual Lab.* 92 nanobodies designed and tested; two showed promising binding to recent variants.
- *AlphaEvolve and ShinkaEvolve.* The circle packing of Lab 0 comes from these papers. Start with ShinkaEvolve if you want to run something.
- *Zephyrus.* The closest to Big Data: the agent must query weather data too large for a prompt.

## Evaluation and failure

*Read the first two after Lab 2.*

**The more you automate, the less you see: Hidden pitfalls of autonomous AI scientists.** Luo, Kasirzadeh, Shah. *PNAS* 123, 2026.
[Paper](https://doi.org/10.1073/pnas.2610214123) | [earlier arXiv version](https://arxiv.org/abs/2509.08713) | [code](https://github.com/niharshah/AIScientistPitfalls)
Controlled tests of two open AI scientists, and a comparison of auditing with and without the run record.

**How Do Agents Fail on AutoResearch.** Fei et al. 2026. *Preprint.*
[arXiv](https://arxiv.org/abs/2608.14905) | [code](https://github.com/PrentisAI/AutoResearchEval)
45 failure patterns from 800 runs. Few are engineering faults; most concern reasoning and honest reporting.

**BadScientist: Can a Research Agent Write Convincing but Unsound Papers that Fool LLM Reviewers?** Jiang et al. ACL 2026.
[Paper](https://aclanthology.org/2026.acl-long.1134) | [project page](https://bad-scientist.github.io)
Papers with no real experiments, accepted by AI reviewers up to 82% of the time (67% at a threshold matched to ICLR's acceptance rate).

**The Little Scientist: What Does the Scientific Method Buy an LLM Agent?** Smith. 2026. *Preprint, single author, one main domain.*
[arXiv](https://arxiv.org/abs/2608.16951) | [code](https://github.com/travis42/little-scientist-dale)
A preregistered ablation. Seven of ten agent designs failed to beat drawing many single answers and keeping the best.

**SciResearch-Eval: Evaluating Scientific Judgment in Autonomous Experimental Agents.** Weston, Torres Contreras, Gongora. 2026. *Preprint.*
[arXiv](https://arxiv.org/abs/2611.21541) | [data](https://github.com/Btwestyo/sciresearch-eval)
Agents measure a material with a simulator that is sometimes wrong. Tests whether they notice, and whether their intervals stay honest.

**Can LLMs Discover Scientific Laws in Real and Parallel Worlds?** Huang et al. 2026. *Preprint.*
[arXiv](https://arxiv.org/abs/2609.01552) | [project page](https://yiyihum.github.io/SciLaws-Bench)
118 problems built from published laws, with altered versions that memory cannot solve. A better fit is weak evidence of a better law.

**PseudoBench: Measuring How Agentic Auto-Research Fuels Pseudoscience.** Liao et al. 2026. *Preprint.*
[arXiv](https://arxiv.org/abs/2606.18060)
200 pseudoscientific claims given to seven agents. The best one resisted 27.4% of the time.

**EviGraph: Evidence-Guided Autonomous Research Agents.** Ren et al. 2026. *Preprint.*
[arXiv](https://arxiv.org/abs/2608.04738)
Links every claim to its experiment before writing, and repairs broken links.

## Benchmarks and measurements

- **[ScienceAgentBench](https://arxiv.org/abs/2410.05080)** (ICLR 2025, [code](https://github.com/OSU-NLP-Group/ScienceAgentBench)): 102 tasks from 44 published papers. Use the corrected 2026 data.
- **[CORE-Bench](https://arxiv.org/abs/2409.11363)** (TMLR 2024, [code](https://github.com/siegelz/core-bench)): can an agent reproduce a published result?
- **[Holistic Agent Leaderboard](https://hal.cs.princeton.edu)** ([paper](https://arxiv.org/abs/2510.11977), ICLR 2026): model, scaffold and cost reported together.
- **[MLE-bench](https://arxiv.org/abs/2410.07095)** (ICLR 2025, [code](https://github.com/openai/mle-bench)): Kaggle competitions, scored in medals.
- **[IG-Bench](https://arxiv.org/abs/2607.08758)** (*preprint*, [project page](https://visionxlab.github.io/IdeasHaveGenomes/)): can a system trace where an idea came from?
- **[METR capability update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)** (November 2026): the length of task agents can finish, and why it is becoming hard to measure.

## Further reading

Not covered in the session.

- **[Critique of Agent Model](https://arxiv.org/abs/2606.23991)**, Xing, Deng, Hou. *Preprint.* What would make a system an agent, not a scripted workflow?
- **[Language Models Can Rewrite Their Own Weights](https://arxiv.org/abs/2611.21885)**. *Preprint.* An open 27B model edits its own weights and improves by 6.6 points on unseen problems.
- **[Dream-RSI](https://arxiv.org/abs/2609.14858)**, Zheng et al. *Preprint.* Uses the history of past searches as a simulator for improving the search strategy.
- **[Dual Exam](https://arxiv.org/abs/2610.31066)**, Rao et al. *Preprint.* Tests agents and world models separately, because a joint score hides which one failed.
- **[SciWalker](https://arxiv.org/abs/2609.30054)**, Li et al. *Preprint*, [code](https://github.com/lichenx1/SciWalker). Generates scientific coding problems for training.
- **[WorldCupArena](https://arxiv.org/abs/2607.18084)**, Wang et al. *Preprint*, [code](https://github.com/wzk1015/WorldCupArena). Forecasts made before the event, so the answer cannot leak.

## Foundations

- Brier (1950), *Verification of forecasts expressed in terms of probability*, Monthly Weather Review 78(1). The score used in Labs 1 and 2.
- Gneiting and Raftery (2007), [Strictly proper scoring rules, prediction, and estimation](https://doi.org/10.1198/016214506000001437), JASA 102.
- Langley, Simon, Bradshaw and Zytkow (1987), *Scientific Discovery*, MIT Press. The BACON programs.
- Lindsay et al. (1993), [DENDRAL](https://doi.org/10.1016/0004-3702(93)90068-M), Artificial Intelligence 61(2).
- King et al. (2009), [The Automation of Science](https://doi.org/10.1126/science.1165620), Science 324. The robot scientist Adam.
- Jumper et al. (2021), [AlphaFold](https://doi.org/10.1038/s41586-021-03819-2), Nature 596.
