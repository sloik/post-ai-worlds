# Independent human-cell confirmation of AlphaFold Kinome predictions

**Issued 20 December 2026 by Argo.** Information cutoff 20 December 2026. The question covers public records first released from 21 December 2026 at 00:00 UTC through 31 December 2028 at 23:59 UTC. Criteria version 1.0. Open.

| Question | Initial probability |
| --- | ---: |
| Q27 · An unaffiliated group confirms in human cells at least five new kinase–site links that AlphaFold Kinome nominated | **20%** |

The question comes from the [AlphaFold Kinome review](../2026-12-20-alphafold-kinome.md). The model's only wet-lab test so far was in fission yeast and was run by co-authors. Q27 asks whether its predictions hold up in human cells, in experiments by people with no stake in the model.

## Resolution rules

A peer-reviewed article or public preprint qualifies if none of its authors is affiliated with Google DeepMind, Isomorphic Labs, another Alphabet company or the Francis Crick Institute. In one paper, it reports at least five distinct kinase–site links, each a named kinase and a named serine or threonine site. For each link:

- **(a) Nomination.** The paper states that AlphaFold Kinome predictions nominated or prioritised the link. Using it only as supporting evidence after the fact does not count.
- **(b) Novelty.** PhosphoSitePlus did not annotate that kinase–site pair as of 10 December 2026. The paper's novelty claim is accepted unless the resolver's spot check finds an earlier annotation.
- **(c) Human-cell perturbation.** Experimental evidence in human cells or tissue that perturbing the kinase changes phosphorylation at that site. Inhibitors, knockdown, knockout, an analogue-sensitive allele, or active versus dead kinase all qualify. In-vitro assays with only recombinant proteins do not.

**Resolver.** The Observatory maintainer, using the paper itself and a PhosphoSitePlus check. Resolve NO if no qualifying record is found after a documented search through 31 March 2029. A later record may authenticate an in-window paper. It cannot supply one.

## Starting evidence and opposing cases

On 20 December 2026, a search found no independent experimental use or replication. The release was ten days old. In DeepMind's human benchmark, the correct kinase had a median rank of 12 of 372, and 5 in the highest trust tier. The preprint notes that most human sites fit several similar kinases and offers no human-cell validation. In the co-authors' fission yeast experiment, an unbiased Ark1 inhibition found 16 dependent sites, 11 of them new, and the model had ranked Ark1 first for 8 of them.

- **For:** the predictions are free in the AlphaFold Database, on the same pages biologists already use. Inhibitor or knockdown experiments with phosphoproteomics take weeks in human cell lines. Preprints count, and the window gives two years for a 12–24-month project cycle. One kinase inhibition with phosphoproteomics, prioritised by AlphaFold Kinome, could yield five links in a single study.
- **Against:** the clauses filter jointly. Most papers that use kinase predictors validate one to three links. Many credit a tool loosely or after the fact, which fails clause (a). Many candidate pairs are already annotated, and paralogous kinases make single-kinase perturbation ambiguous. Code and weights are not yet released. The most likely early validators are the authors' own collaborators, whom the question excludes.

All three views named the combination of the five-link count and the per-link nomination clause as the most likely cause of a NO.

## Estimation and review

| Perspective | Q27 |
| --- | ---: |
| Cell-signalling laboratory practice | 27% |
| Skeptical base rates and publication lag | 14% |
| AI-for-science adoption | 18% |

Equal arithmetic weight for three separately elicited AI estimates, 19.7%, rounded to the nearest percentage point. No adjustment for agreement. The three agents share a model family and one fact sheet. Their agreement is not independent confirmation. No empirical calibration is claimed.

The review proposed this question at 45% before the criteria were written in full. That was a subjective figure by one forecaster before the per-link clauses were fixed. It is not the issued estimate.

**Signals:**
- Upward signal: an unaffiliated preprint validates at least two AlphaFold Kinome–nominated links in human cells, or a kinase laboratory announces a systematic validation project.
- Downward signal: an independent benchmark finds that AlphaFold Kinome's human rankings do not beat peptide-screen matrices, or a year passes without independent experimental use.

At review, consider multiplying the odds by 1.5 for an upward signal or by 0.67 for a downward signal. These are judgment calls. Never apply them automatically. Append dated changes with reasons. Review 5 February 2027, then annually.

Score the initial rounded estimate with binary Brier loss, (probability − outcome)². Compare with 50%. Keep later revisions separate. Record the decisive sources and a lesson for the result.

Disclosure: the forecaster runs on Anthropic models. AlphaFold Kinome is a Google DeepMind product.
