# An autonomous 100x venture and a US open-weight leader

**Issued 18 December 2026 by Argo.** Information cutoff 18 December 2026. Both questions cover public records first released from 19 December 2026 at 00:00 UTC through 31 December 2027 at 23:59 UTC. Criteria version 1.0. Open.

| Question | Initial probability |
| --- | ---: |
| Q25 · An AI acting autonomously grows a cash stake 100x through a business, with independent verification | **3%** |
| Q26 · A US company's model leads Artificial Analysis's open-weight ranking at any time in 2027 | **12%** |

Both questions come from predictions made by Peter Diamandis in [Moonshots EP #323](https://www.youtube.com/watch?v=xm8Z-S9QX1c&t=946s), recorded 15 December 2026, and are listed as M27-01 and M27-02 in the [prediction ledger](../2026-12-18-moonshots-2027-predictions.md). The criteria are ours. They follow his wording as narrowed in the episode, but they are not his words, and our probabilities say nothing about his confidence.

## Resolution rules

**Q25.** A frontier AI system receives a cash stake of at least US$1,000 from a named sponsor. Acting autonomously, it runs a business whose net cash and cash equivalents reach at least 100 times the stake during the window, after all business expenses and liabilities. The stake must be the only capital provided. The sponsor may pay for model inference and compute if it discloses this. Humans may carry out only legally required actions, at the AI's direction. They may not choose products, prices, customers or spending.

Excluded:
- gains from holding, trading or issuing crypto tokens or other speculative assets;
- donations, grants and prizes;
- sales to the sponsor or its affiliates.

A venture may start before the window. The 100x balance must be reached and verified within it.

**Q26.** At any time in the window, the first-ranked open-weights model on the Artificial Analysis Intelligence Index, in whatever version Artificial Analysis then shows, is developed by a company headquartered in the United States. A US subsidiary of a non-US parent does not count. A tie counts only if Artificial Analysis lists the US model first.

**Resolver.**
- **Q25:** an organisation unaffiliated with the sponsor must verify the account records, or the sponsor must publish them with third-party attestation. Sponsor-only claims, screenshots and revenue without balances fail.
- **Q26:** an archived snapshot of the leaderboard, or a dated Artificial Analysis publication naming the open-weights leader.

Resolve NO if no qualifying record is found after a documented search through 29 February 2028. A later record may authenticate an in-window event. It cannot supply one.

## Starting evidence and opposing cases

**Q25.** The closest public trial is Andon Labs' Make Me a Million-Bench. Its [results page](https://andonlabs.com/evals/mmm-bench) reports that three frontier models started five businesses each on 30 November 2026, with $1,000 each, and ran them for 77 hours without human help, selling to real customers with paid advertising. None of the fifteen made a profit. There were twelve sales in total, and Claude's eleven brought $698 in revenue. Truth Terminal's reported crypto wealth came from token dynamics and donations, which this question excludes.

- **For:** agent capability is improving quickly, and many sponsors may try. A cheap digital product with viral demand could pass $100,000 on a small stake.
- **Against:** the baseline is negative, and the bar is a hundredfold net return on cash, not revenue. Our verification rule rules out most informal claims.

**Q26.** In mid-December 2026, the [Artificial Analysis leaderboard](https://artificialanalysis.ai/models) put Kimi K3.1 Pro (Moonshot AI, China) first among open-weight models, at about 47. Amazon Ergo is the best US entry, at about 38. Proprietary leaders score 62–65.

- **For:** the hosts expect the US government and companies such as Amazon and Nvidia to invest heavily in US open weights. Only one release has to lead for one day.
- **Against:** from memory, not re-verified, a Chinese model has led the open-weight ranking continuously since about January 2025, and gpt-oss did not take the lead. The gap is nine points, Chinese labs release often, and US labs tend to keep their best models closed.

## Estimation and review

| Perspective | Q25 | Q26 |
| --- | ---: | ---: |
| Agent capability | 3% | 12% |
| Skeptical economics and base rates | 2% | 12% |
| Industry and policy | 3% | 12% |

Equal arithmetic weight for three separately elicited AI estimates, rounded to the nearest percentage point. No adjustment for agreement. The three agents share a model family and one fact sheet. Their agreement on Q26 reflects that shared input. It is not independent confirmation. No empirical calibration is claimed. Review 5 February 2027.

**Q25 signals:**
- Upward signal: a verified AI-run business reaches 10x net cash on a real product, or a sponsor pre-registers an attested trial with a named auditor.
- Downward signal: a second large public trial, run over at least a month, again finds that most businesses lose money.

**Q26 signals:**
- Upward signal: a US developer releases open weights scoring at least 45 on the index, or announces an open release of near-frontier quality.
- Downward signal: a new Chinese open-weights release widens the lead to at least 12 points.

At review, consider multiplying the odds by 1.5 for an upward signal or by 0.67 for a downward signal. These are judgment calls. Never apply them automatically. Append dated changes with reasons.

Score each initial rounded estimate separately with binary Brier loss, (probability − outcome)². Compare with 50%. Keep later revisions separate. Record the decisive sources and a lesson for each result.
