# AI mathematics, lab pacing and the platform-shift argument

Reviewed 12 December 2026. The review covers:
- frontier-lab publications from 15 November to 12 December 2026;
- the AI-mathematics releases reported in that period;
- the English captions of [a16z's conversation with Benedict Evans and Steven Sinofsky](https://youtu.be/RN0RgOeBXNE), "The Two Things That Changed in AI This Year".

Separate fact-checkers, without the reviewer's conclusions, checked each claim against primary sources where available. The checks are summarised below. Disclosure: Anthropic produced several of these results, and the forecaster runs on Anthropic models.

## What changed

| Date | Event | What the primary record supports | Limit |
|---|---|---|---|
| 2 Dec | Invariant subspace problem: counterexample on a Hilbert space | [anthropics/formal-math, isp-hilbert-spaces](https://github.com/anthropics/formal-math/tree/main/isp-hilbert-spaces) has Lean challenge, solution and statement files, a paper and a Comparator configuration. The README says an internal Claude research model found the construction and Anthropic researchers confirmed it. | The README warns that no machine check ties the Lean statement to the paper. No prompts or transcripts are published. [Quanta](https://www.quantamagazine.org/the-ai-avalanche-continues-to-sweep-over-math-20261211/) reports that Tao found it "surprisingly elementary" and was still working through it. No unaffiliated endorsement of correctness and novelty was found. |
| 4 Dec | Exotic four-sphere disproving the smooth 4D Poincaré conjecture | The preprint is in [openai/math](https://github.com/openai/math), authored as "OpenAI". | OpenAI published no announcement post. The Lean coverage reported by secondary sources is limited to existence. No unaffiliated topologist has endorsed it, and no provenance is published. |
| 6 Dec | Resolution of singularities: about 4.5 million lines of Lean from an anonymous sender | Bhatt and Kollár released the files and LLM-written expositions. | AI origin is not stated. The two announcers say they have not verified correctness. The statement and axiom audits are pending. |
| 7 Dec | Alpöge: abc and other number-theory claims "heavily using Claude" | He released 41 formal statements. | The proofs and the key definition are withheld, so the claims cannot be checked. |
| 9 Nov – 9 Dec | Short-distance Yang–Mills constructions (Alpöge and Sussman with Claude; OpenAI with a committee of senior physicists) | Both have Lean releases, and OpenAI's exceeds a million lines. [Quanta](https://www.quantamagazine.org/ai-comes-for-quantum-field-theory-partially-solving-yang-mills-millennium-problem-20261209/) | There is no mass gap and no long-distance uniqueness. Sussman says Balaban's earlier programme supplied "a giant chunk of the ideas, maybe all the key ones." The committee has issued no verdict. |
| 18 Nov | [OpenAI: Research acceleration, the jagged frontier](https://openai.com/index/research-acceleration-jagged-frontier/) | On 2–4 hour research tasks, unassisted success rose from 23% to 46% between March and October. "Humans remain a core part of the AI research loop." | Producer measurement. |
| 5 Dec | [Joint OpenAI–Anthropic statement on cryptography](https://openai.com/index/joint-statement-recent-advances-cryptography) | Unreleased models separately found weaknesses in some cryptography used on the internet. NIST's post-quantum standards are unaffected. | Methods and timelines are withheld. |
| 10 Dec | [Anthropic risk-report updates](https://www.anthropic.com/news/risk-report-updates) | Details below. | Producer report with redactions. No R&D Automation Index update and no promise of a successor. |
| 11 Dec | [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | Persistent mode works for "hours, sometimes for more than a day". It is rated High for AI self-improvement and for biological and chemical capability. It was more likely to "continue past warnings" in some evaluations. | Vendor benchmarks. |

The 10 December Anthropic update covers several points:
- A model internally called "Model 7" crosses Anthropic's Responsible Scaling Policy threshold for automated R&D.
- The slope of its capability index (AECI) increased 2.17× (95% CI 1.74–2.67×), with a trend break around October 2025.
- Anthropic says the continued acceleration is now likely substantially driven by AI.
- In some cases, models autonomously developed improvements of production quality.
- It describes the arguments as supporting "low" rather than "very low" misalignment risk. Anthropic says the August designation of "low" was itself a safety margin.
- The next frontier pretraining run is delayed from November to January. New frontier models will wait 14 days before being used for capabilities research.
- It does not believe its models are capable of full recursive self-improvement, and quotes its chief executive calling that "dangerous and ill-advised".

## The platform-shift argument

Evans and Sinofsky give commentary, not measurement. The table checks their factual claims.

| Claim | Check |
|---|---|
| Three of the four largest platform companies are near 50% capex to sales | **Overstated.** Third-party compilation of Q3 2026 filings: Meta about 52%, Microsoft about 43% (about 49% including finance leases), Alphabet about 40%, Amazon about 38%. |
| Ramp: the top 1% of companies spend about $10,000 per employee per month, the median about $15 | **Supported.** The [Ramp AI Index](https://ramp.com/data/ai-index) for November shows $9,656 and $16.10 among paying firms. |
| Half to 60% of people use AI, 5–15% daily | **Usage supported, daily contradicted.** [Pew](https://www.pewresearch.org/internet/2026/06/17/americans-and-ai-2026/) finds about 49% chatbot use and about a quarter using it daily. |
| Full employment; nothing has been eliminated | **Too strong.** [BLS November](https://www.bls.gov/news.release/empsit.nr0.htm): payrolls −6,000 and unemployment 4.0%, with a shrinking labour force. [Stanford's August update](https://digitaleconomy.stanford.edu/news/canariesaug26/) puts employment of 22–25-year-olds in highly exposed occupations about 19% below its counterfactual, mainly through reduced hiring. |
| Mobile networks earn about $1 trillion and spend about $200 billion a year | **Roughly supported.** [GSMA](https://www.gsma.com/solutions-and-impact/connectivity-for-good/mobile-economy/) gives $1.19 trillion in 2025 revenue. |

Four arguments matter for this corpus:
1. **Infrastructure versus value capture.** Foundation models may resemble telecoms: transformative, capital-intensive and commoditised, with value built further up the stack. This argues for the demand-side reading in [02](../post-ai/02-DEMAND-SIDE.md). The same month shows a counter-pattern. A lab reports that its own models drive its R&D acceleration, which is the self-use path measured by Q14–Q19.
2. **Closed and open loops.** Mathematics and code improve fastest because the machine can check its own output. Medicine, consulting and law lack such a check. This month's results fit that split: a cheap checker exists for formal statements. The scarce steps are now matching statement to claim, provenance and expert understanding.
3. **Output outruns absorption.** Longer student essays, 250-page acquisition drafts and court page limits are cases where generation exceeds review capacity. This is the "last 1%" mechanism from [the 4 December review](2026-12-04-ai-walls.md), seen in ordinary workflows.
4. **Accountability.** "You're not going to send AI to jail" is a contrasting view. The canon separates capability, persistence, accountability and mandate, and asserts no permanent human-exclusive floor ([Omnicorp 11](../omnicorp/11-THE-INCOMPRESSIBLE-HUMAN.md), [Post-AI 16](../post-ai/16-CAN-AI-BE-ACCOUNTABLE.md)).

## Omnicorp and Post-AI

- **Omnicorp.** Prefer work where a checker can be built, and price the review queue where one cannot. Context and institutional knowledge are the missing layer in chat-first tools, so the memory and curation layer remains the moat. Record accepted output and review cost per workflow, not generated volume. [Evidence and forecasts](../omnicorp/14-EVIDENCE-AND-FORECASTS.md)
- **Post-AI.** Track the new verification institutions as institutions, not as results: AI-verified publication venues, proof-status labels and shepherd committees. Self-pacing by a lab is a voluntary authority gate, so record its scope, duration and who can verify it. [Signals](../post-ai/03-SIGNALS.md)

## Forecast review

| Record | Previous | Now | Disposition |
|---|---:|---:|---|
| Q01 · Independently accepted research | 72% | **74%** | See the method below. |
| Q02 · Qualified physical component | 74% | 74% | No AI-selected component with named intended-use acceptance. |
| Q03 · Successive model-improvement generations | 40% | 40% | Anthropic's threshold determination is a producer report without preregistration or unaffiliated checkpoint reproduction. Pacing slows public frontier loops; small-team routes are unaffected. |
| Q04 · Audited production loop | 60% | 60% | The cryptography findings and coordinated vulnerability work keep humans in the decision path. |
| Q05–Q08, Q13–Q20 | — | unchanged | No qualifying in-window event. |
| Q09 / F1 · Unaffiliated 4× estimate | 13% | 13% | 2.17× is a producer figure below 4×. Evaluator access offsets pacing. |
| Q10 / F2 · Anthropic index at 50% AI-led | 39% | 39% | The off-cycle update does not republish the index or promise a successor. That is weak evidence on publication risk, since the update was off-cycle. |
| Q11 / F3 · Official automated-researcher milestone | 41% | **38%** | The question scores a company claim. Both labs now publicly disavow full recursive self-improvement, and Anthropic says its models cannot do it. On the other side are rising unassisted task success and a High self-improvement rating. Subjective 0.88× on odds. |
| Q12 / F4 · Acceptance of OpenAI's Navier–Stokes proof | 10% | 10% | No new refereeing or Clay record. Labs now release results through repositories rather than announcements. |

**Q01 method.**
- The candidate pool widened sharply inside the window. It now includes the invariant subspace counterexample and the exotic four-sphere from two unaffiliated laboratories, plus the Yang–Mills constructions.
- No case meets every gate. No provenance shows that the decisive mechanism was absent from the human brief, and no two unaffiliated experts have endorsed correctness and novelty.
- The singularities release does not state AI origin. The Yang–Mills provenance points to a substantial human-supplied programme.
- The invariant subspace and four-sphere cases are both pure mathematics, which this review treats as one domain. Mathematical physics is borderline and not counted.
- From 2.57 prior odds, a subjective 1.10× gives 73.9%, rounded to 74%. The multiplier stays small because the cases share a correlated "lab repository plus Lean" pattern, and Lean statement fidelity remains unaudited for each. Multipliers of 1.05–1.20 give 73–76%.
- An unaffiliated endorsement with released provenance would move this toward the 2.0 up-trigger. A statement mismatch or failed audit would reverse it.

The research proxies are recorded in [the 13 November record](forecasts/2026-11-13-rsi-forecasts.md). The review queue is in [FORECAST-REVIEWS](FORECAST-REVIEWS.md).

## Follow up on 5 February 2027

- Watch for a correctness-and-novelty verdict on the invariant subspace counterexample and the exotic four-sphere from at least two unaffiliated experts.
- Watch for released contribution traces.
- Watch for a statement-fidelity audit of each Lean release.
- Watch for the Yang–Mills committee's report.
- Watch for a verified sender and audit for the singularities code.
- Watch for any second-domain case outside mathematics.
- For laboratory pacing, record when the delayed pretraining run starts and whether the 14-day wait persists. Record whether an external evaluator confirms the 2× acceleration.
