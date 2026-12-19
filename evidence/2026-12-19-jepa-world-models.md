# Robots that learn from experience, and the people paid to supply it

Reviewed 19 December 2026 · No forecast changes. Q01 remains open at **74%** through 31 December 2028.

Turing Post's [Attention Span episode on JEPA](https://www.youtube.com/watch?v=eVI9cKFtUjc), published 19 December 2026, reviews a year of research on world models: AI systems that learn how the physical world behaves and plan by imagining the result of an action. It argues that the next large cost in AI is collecting real physical experience, on top of the cost of compute. None of our 26 questions covers robots learning from the physical world, so we checked whether the episode supports a new one.

## What the sources establish

| Video | Claim | What the source supports |
| --- | --- | --- |
| [03:33](https://www.youtube.com/watch?v=eVI9cKFtUjc&t=213s) | About 440 arXiv papers with JEPA in the title since 2022, 370 of them in 2026 | The host's own team count. We did not reproduce it. It measures research attention, not capability. |
| [08:01](https://www.youtube.com/watch?v=eVI9cKFtUjc&t=481s) | A 28-page paper proves, with Lean 4, that JEPA and LeJEPA can fail at every global optimum | The [abstract of arXiv 2612.26987](https://arxiv.org/abs/2612.26987) (single author, 16 December 2026) constructs one stationary process and one fixed task. On it, the input permits 99% accuracy but every globally optimal code permits 1%. Lean 4 checks these finite counterexamples. The result shows that the objective can fail, not that it usually does. The host's criticism that the setup is rigged is shared by Randall Balestriero. He co-authored LeJEPA and is not a neutral reviewer. |
| [16:45](https://www.youtube.com/watch?v=eVI9cKFtUjc&t=1005s) | A world model trained on perfect expert demonstrations learns how scenes continue, not what an action causes. Perturbing the demonstrations fixes much of this. | The [abstract of arXiv 2612.28528](https://arxiv.org/abs/2612.28528) (17 December 2026) reports success on goals beyond the expert's trajectories rising from 23.9% to 71.9% across seven Meta-World tasks. These are simulated, producer-reported results. The episode's claim that 750 perturbed demonstrations beat 6,000 clean ones is not in the abstract, and we did not check it. |
| [16:22](https://www.youtube.com/watch?v=eVI9cKFtUjc&t=982s) | For contact-rich physics, reasoning about alternative outcomes from passive video hits a provable limit | Reported from the host's conversation with Balestriero about a paper he co-authored. We did not check it. |
| [20:41](https://www.youtube.com/watch?v=eVI9cKFtUjc&t=1241s) | AMI Labs' chief executive says a system cannot learn reality while locked in a lab | Attributed to a TechCrunch launch interview. AMI Labs raised about $1.03 billion in March 2026 and had no public product in [TechCrunch's July coverage](https://techcrunch.com/2026/07/16/why-ami-labs-alexandre-lebrun-wont-call-his-ai-agi-or-superintelligence/). |

## The labour behind physical experience

The episode leaves out who collects real-world experience, and that is the part relevant to post-AI work. Paid collection already happens at scale.

- **China.** On 24 March 2026, JD.com [announced plans](https://pandaily.com/jd-com-reveals-latest-ai-progress-across-models-digital-humans-and-embodied-intelligence) to involve over 100,000 employees and up to 500,000 outside participants, collecting 5 million hours of human-activity video within a year and 10 million within two. These are plans, and the report does not say whether participants are paid. A [China Factor report of 11 November 2026](https://chinafactor.news/2026/11/11/china-robot-training-data-boom-bust/) cites an industry estimate of about a million part-time collectors nationwide. In it, the price of four-camera footage fell from 120 yuan an hour in late May to 30–60 yuan by August, suppliers failed because clients rejected much of their footage, and about 20% of crowdsourced footage was usable across the industry. These figures come from Chinese business media and interested parties.
- **United States.** DoorDash [launched Tasks on 19 March 2026](https://thenextweb.com/news/doordash-launches-tasks). It pays couriers per task, including filming household chores, and says Dashers have completed more than two million tasks since 2024 across all task types. That is a task count, not a count of people paid. Pay floors and data rights were not disclosed.

We considered a question about when one company would document paying 100,000 people a year for this work. We did not open it. JD.com's announced plan alone could resolve a global version, which would make it close to a formality. The useful uncertainty is whether this becomes a durable occupation or a brief boom, and the evidence above already points to falling prices and high rejection rates. We record it as a [signal](../post-ai/03-SIGNALS.md#who-gets-paid-to-teach-robots) instead.

## Forecast decision

**Q01 (74%)** accepts formal verification as one way to check a result. The arXiv paper is a reminder that a machine-checked proof can be correct and still answer a narrow, constructed question. Q01 already guards against this. Each result also needs public endorsement of correctness and novelty from two unaffiliated experts, or substantive independent reuse. A verified proof alone does not qualify. No change.

**Q02 (74%)** concerns AI-originated physical components that clear qualification. World models for robot control are a different route, and nothing here moves it. **Q22 (3%)**, on governments requiring machine-checked proof for software, is unaffected. The remaining questions concern research, deployment, policy, compute or desktop work that the episode does not address. All 26 forecasts remain unchanged.

**Next review, 5 February 2027.** Check whether JD.com reports how many people it actually paid, whether collection prices keep falling, and whether a lab shows a robot learning a new task from its own practice outside a laboratory.
