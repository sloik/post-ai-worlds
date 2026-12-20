# A shorter shortlist, the same wet lab

Reviewed 20 December 2026 · Q01 remains open at **74%** through 31 December 2028. **Q27 opens at 20%**: an independent human-cell confirmation of five new AlphaFold Kinome links by the end of 2028. Two further forecasts are proposed and not registered.

AI Copium's [video on AlphaFold Kinome](https://www.youtube.com/watch?v=7pe-6q9Mv0Q), published 20 December 2026, presents Google DeepMind's 10 December release as a step towards a "virtual cell": a simulation precise enough to test treatments on a digital copy of a patient's cells. We checked the video against the [DeepMind announcement](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/) and the accompanying preprint, [*Structure-based prediction of kinase signalling across evolution*](https://www.biorxiv.org/content/10.64898/2026.12.10.772706v1) (Basu, Zielinski, Assael, Curran et al.).

## What the sources establish

Kinases are enzymes that switch other proteins on or off by attaching phosphate groups to them. For more than 95% of known switch sites, nobody knows which kinase is responsible. AlphaFold Kinome is a version of AlphaFold 3 adapted with small trainable modules. For each site, it ranks every candidate kinase and adds a trust score that tells the user when to ignore the ranking.

| Video | Claim | What the source supports |
| --- | --- | --- |
| [03:49](https://www.youtube.com/watch?v=7pe-6q9Mv0Q&t=229s) | Over 150 million predictions across six species | Confirmed by the announcement. The species are human, mouse, fruit fly, nematode worm, budding yeast and fission yeast. The predictions cover **serine/threonine kinases only**. The preprint states that tyrosine kinases, a family that many cancer drugs target, were "not evaluated or released". |
| [04:35](https://www.youtube.com/watch?v=7pe-6q9Mv0Q&t=275s) | The correct kinase falls in the top 12 of 372, against the top 33 for the best experimental method | Confirmed as a **median rank** on 617 held-out human sites. The experimental baseline is peptide-screen scoring matrices. The automatic captions say "AlphaFold-Multimer" here and at 05:51, but the model is derived from AlphaFold 3. Sequence-only models scored 44 and 46. Plain AlphaFold 3 performed poorly, so structure prediction alone does not solve the problem. |
| [05:04](https://www.youtube.com/watch?v=7pe-6q9Mv0Q&t=304s) | Top five for the most confident predictions | Confirmed: median rank 5 in the highest trust tier, against 51 in the lowest. The four trusted tiers cover 78.8% of more than 211,000 human sites. |
| [05:51](https://www.youtube.com/watch?v=7pe-6q9Mv0Q&t=351s) | Trained only on human and mouse data, it ranks the correct kinase in the top four of 109 in fission yeast | Confirmed: median rank 4, against 17 for matched human scoring matrices. The preprint notes that the smaller kinome explains part of the improvement over the human result. |
| [06:42](https://www.youtube.com/watch?v=7pe-6q9Mv0Q&t=402s) | Living yeast cells confirmed new biology, including 11 sites never linked to the kinase | Confirmed, with a narrower meaning. Switching off the cell-division kinase Ark1 and measuring the whole proteome found 16 sites on 14 proteins that lost phosphate tags within 15 minutes. Eleven had not been linked to Ark1. Across all 16, the model had ranked Ark1 first for 8 and in the top five for 13. The preprint does not give these ranks for the 11 new sites separately, nor say how many predicted Ark1 targets did not respond. It calls the new sites "candidate direct" substrates. The experiment came from Paul Nurse's laboratory at the Francis Crick Institute, and Nurse and Curran are **co-authors**. This is collaborator validation, not independent replication. |
| [07:28](https://www.youtube.com/watch?v=7pe-6q9Mv0Q&t=448s) | A Gemini agent connected a tumour-suppressor mutation to cell metabolism | Confirmed and correctly hedged in the video. The agent linked PTEN mutation to phosphorylation of the coenzyme A regulator PANK4 in public tumour cohorts. The preprint calls this a "retrospective illustration": the mechanism was already published. |
| [09:23](https://www.youtube.com/watch?v=7pe-6q9Mv0Q&t=563s) | A step towards a virtual cell, alongside AlphaGenome and "Cell Gemma" | The announcement uses the phrase "a step closer to a virtual cell" and cites AlphaGenome. It does not mention Cell Gemma, which we did not check. The preprint's own claim is narrower: the model's "primary role is to generate hypotheses and narrow experimental search rather than replace experiment". |
| [11:18](https://www.youtube.com/watch?v=7pe-6q9Mv0Q&t=678s) | Google is "one of the only top AI labs going for the virtual cell" | The host's opinion. We did not check it. From memory, not re-verified: the Arc Institute and the Chan Zuckerberg Initiative also describe virtual-cell programmes. |

**Access.** Precomputed predictions are free for non-commercial research in the AlphaFold Database. DeepMind also ships the model as a "science skill" for its Antigravity agent environment. The preprint says code and model weights "will be released upon final publication". Both the announcement and the preprint are reports from the producer, and the preprint has not yet been peer reviewed.

## What it means for post-AI work

The result is a good example of where discovery effort moves when prediction improves. On the benchmark, the median shortlist shrinks to about a third. Whether working biologists actually test fewer candidates has not been measured. The experiment is still the decisive step. The trust tier works as a routing rule: it says which predictions deserve wet-lab time and which should be set aside. The Ark1 result shows the payoff when the candidate set is small and a fast in-vivo test exists. Human cells, with several similar kinases able to modify most sites, are the harder case. The preprint offers no human-cell validation.

The agent example points in the same direction. An agent can search a released atlas against public patient data and produce hypotheses cheaply. The one published case rediscovered a known mechanism. Until a lab confirms an agent-proposed link that was not already known, this demonstrates a workflow, not a discovery.

## Forecast decision

**Q01 (74%)** requires a result whose decisive idea came from AI, reproduced blind or formally verified, with endorsement from two unaffiliated experts, and a second qualifying result in another domain from a separate originator. The Ark1 experiment found new biology, and the model had ranked Ark1 highly for most of the affected sites. Wet-lab confirmation came from co-authors, though. The model ranks known candidates and does not propose a research direction. The result falls short of the registered criteria. It strengthens the case that biology could supply the second domain once an unaffiliated group confirms predictions. No change.

**Q02 (74%)** concerns physical components, and Q03 concerns model checkpoints; neither is affected. The other questions concern deployments, policies, compute or labour. All 26 existing forecasts keep their probabilities.

## Registered and proposed forecasts

**Q27 (20%), registered.** By 31 December 2028, does an unaffiliated group confirm in human cells, in one paper, at least five new kinase–site links that AlphaFold Kinome nominated? Full criteria, opposing cases and the three component views are in the [forecast record](forecasts/2026-12-20-alphafold-kinome-human-validation.md). An earlier draft of this review proposed 45%. That was one forecaster's figure before the per-link criteria were written, and the registered estimate replaces it.

The next two remain proposals for the 5 February 2027 review. Neither is registered.

- **Code and weights released (55%).** By 31 December 2027, Google DeepMind releases the AlphaFold Kinome inference code and model weights, even under access-controlled non-commercial terms. *For:* the preprint makes that promise. From memory, not re-verified, AlphaFold 3 code followed about six months after its paper. *Against:* from memory, not re-verified, AlphaFold 3 weights stayed behind an access request and the release was criticized as late. Peer review of this preprint might not finish in 2027.
- **A virtual-cell model that beats simple baselines (needs a baseline search first).** By a fixed date, a model predicting how human cells respond to unseen genetic or drug perturbations beats a mean or linear baseline on a public benchmark run by an independent organisation. From memory, not re-verified: published comparisons through 2025 found that such baselines often matched deep models. Before this question can receive a probability, we need to confirm that a recurring benchmark with a stable resolver exists.

These questions test a narrower claim than the video's vision of virtual patients. Whether AI-ranked hypotheses survive independent experiments is the first step, and it can be scored within two years.

**Next review, 5 February 2027.** Check for a peer-review decision, any release of code and weights, and the first unaffiliated paper that uses the atlas for experimental work.
