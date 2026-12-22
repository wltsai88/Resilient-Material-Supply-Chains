# Resilient Material Supply Chains

## Phase 2 — Fixed review capacity

[Download the Phase 2 evidence package](phase2/Phase2_Evidence.zip) · [Reproduction instructions and dataset terms](phase2/README.md)

The archive contains code, protocol, predictions and checksums for 1,200 constructed material scenarios, 8,276 ShARC dialogues and 2,091 ContractNLI pairs. The external tasks test routing in separate domains. Material labels have no independent expert validation. The ShARC-derived tables carry CC BY-SA 3.0. See the package for attribution and other terms.

SHA-256 `9b0c21d5542b4b46e1c533374e614be443485bf7bf47b68498f4ef914092be2e`

### Post hoc analysis for Table 9

[Browse the code and results](phase2/crossed-replay/) · [Download the reproducible package](phase2/Crossed_replay.zip)

The replay exchanges the hybrid and NLI selectors while keeping the action model fixed. At 80% automation, the hybrid made 88 errors on its own selection and 40 on the NLI selection. At full automation, NLI made eight more errors than the hybrid. Six targeted changes to the 60 stipulated labels could erase the gap at 80% automation. No independent product adjudication was performed.

This supplement uses the saved predictions from [Phase 2 on Zenodo](https://doi.org/10.5281/zenodo.25155731) and is separate from that release. Run `python replay.py` from the extracted folder with Python 3 and NumPy.

Supplement ZIP SHA-256 `89e6f6d45113073c133aa83896cf82dc3709f986ecb29bc64e10b8428a9a26ef`

## Original synthetic experiment

**Open data and research materials:** [CC BY 4.0](DATA_LICENSE.md)

This repository creates 3,255 new synthetic material requests and 84 policy documents, evaluates nine configurations, logs evidence and decisions, and runs separate cost and bargaining models.
Implementation scope: this repository implements the manuscript specification using newly generated synthetic records. The original generation script, exact policy/template text, original records, and random draw sequence are not included. Some manuscript counts differ from the computed outputs; the differences are recorded in `artifacts/results/paper_comparison.csv`. See `docs/PROVENANCE.md` before citing results.
Quick start
Python 3.10 or newer:
```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell instead: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-lock.txt
python run_benchmark.py
python -m unittest discover -s tests -v
```
An existing `artifacts` directory is refreshed by a full run. To retain archived results, use a new output location:
```bash
python run_benchmark.py --output artifacts_new_run
python run_benchmark.py --generate-only --output generated_only
```
No API key, GPU, LLM service, blockchain node, or licensed policy corpus is needed. The stored outputs include all individual predictions and simulation outcomes. `requirements-lock.txt` records the versions used to generate the archived results; `requirements.txt` gives supported dependency ranges.
Where the 3,255 records come from
Item	Generation rule
Population	Seven material families × 465 requests = 3,255
Labels	2,604 compliant; 651 with exactly one violation
Negative categories	Seven categories × 93 = 651
Families	Titanium alloy, nickel superalloy, aluminum alloy, stainless steel, ceramic, polymer, composite
Policy corpus	Seven families × four revisions × (one release policy + two notes) = 84
Request revisions	v1 or v2, using zero-based policy revision indices v0–v3
Randomness	NumPy PCG64, seed 20260924
Composition	Dirichlet(2, 3, 4), six decimals, last component adjusted to sum to one
Text split	15 complete template groups × 217; five folds hold out three groups each
Independent check	A second predicate implementation audits every generated label
Process bounds, quota, territory, and redistribution rules follow manuscript §4.1. Every rule and newly chosen detail is documented in `docs/PROVENANCE.md`. These records are synthetic, and the policy values are fictional normalized examples, not usable manufacturing specifications.
Experiments
Always approve and restricted keyword baselines.
TF-IDF/logistic regression and BM25 top-1 policy plus TF-IDF/logistic regression, fitted on training folds only.
Fixed-v1 rules, unscoped BM25 plus rules, direct policy lookup, and scoped evidence checking.
Ablation without process/composition predicates.
Missing-policy and wrong-version stress tests, including explicitly unsafe approval comparators.
Analytical gas-equivalent cost model and 20-round bargaining simulation, with 10 runs at each of six load parameters.
BM25 uses positive IDF, k1=1.5, b=0.75, binary query-term occurrence, and document-ID tie-breaking. The two learned systems use a train-only 1,800-feature unigram/bigram vocabulary and class-balanced 250-step logistic optimization. There is no generative LLM or measured ledger deployment in this implementation.
Labels, assigned anomalies, gold policy IDs, and fold identifiers are stored separately from operational input records. A positive label means compliance; false approvals are approvals of noncompliant requests. Escalation is a third outcome, with coverage reported separately.
Outputs and actual results
Start with `artifacts/results/REPORT.md`. The report contains the actual computed results for this implementation and explains the comparison limits.
Path	Contents
`artifacts/data/requests.jsonl`	3,255 operational inputs, without labels or gold policy IDs
`artifacts/data/policies.jsonl`	84 fictional documents and explicit structured rules
`artifacts/data/targets.csv`	Labels, single-violation categories, gold evidence IDs, input hashes
`artifacts/data/folds.csv`	Template group and held-out test fold for each request
`artifacts/results/predictions.csv`	29,295 out-of-fold or fixed-system decisions with reasons and evidence
`artifacts/results/stress_predictions.csv`	26,040 individual stress-test decisions
`artifacts/results/retrieval.csv`	Per-request gold ranks and top-1 evidence
`artifacts/results/fold_training_audit.json`	Train/test group membership and fitted vocabulary sizes
`artifacts/results/bargaining_pairs.csv`	195,300 independently sampled pair outcomes and parameters
`artifacts/results/paper_comparison.csv`	Reported manuscript claims compared with computed counts
`artifacts/results/figure3_cost.png` … `figure5_classification.png`	Figures from computed outputs
`artifacts/manifest.json`	Seed, RNG, package versions, generation status, and counts
`artifacts/checksums.sha256`	SHA-256 for generated data/results
The scoped and direct-lookup systems both reach 100% on these generated deterministic rules; removing material checks exposes 186 false approvals. At 20% invalid submissions the cost equation yields 11.9378% savings. Template-sensitive and missing-evidence counts differ from the manuscript; inspect the comparison file rather than attributing historical table values to this run. Artificial agreement with those values is not enforced.
Source structure
Module	Responsibility
`src/rmsc/data.py`	Policies, synthetic requests, templates, independent label audit
`src/rmsc/retrieval.py`	BM25 and scope filtering
`src/rmsc/decision.py`	Predicates, evidence guard, decisions and reasons
`src/rmsc/learning.py`	Train-only TF-IDF and logistic optimizer
`src/rmsc/evaluation.py`	Folds, baselines, metrics, stress tests, bootstrap intervals
`src/rmsc/simulation.py`	Cost model and bargaining
`src/rmsc/report.py`	Figures and manuscript comparison
`tests/test_research_contract.py`	Data, leakage, evidence, metric and model checks
Chinese usage guide: `README_zh-TW.md`.
## Public repository and licensing

The public repository is https://github.com/wltsai88/Resilient-Material-Supply-Chains.

- **Open data and research materials — [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).** This covers the author-created [synthetic requests, fictional policies, labels, and evaluation folds](artifacts/data), [experimental outputs, tables, and figures](artifacts/results), and [research documentation](docs). See the [data license and attribution guidance](DATA_LICENSE.md).

For citation details, see CITATION.cff. Cite the specific commit used for analysis. The manuscript is not distributed in this repository; its specification and SHA-256 are recorded in docs/SOURCE.json.
