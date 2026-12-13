# Phase 2 | Fixed review capacity

The manuscript reports measured comparisons. Phase 1 is a separate pilot. No Phase 1 accuracy result is pooled with this test. No professional certification, human expert review, GPT benchmark, generated answer benchmark or public preregistration is claimed.

## Reproduce
Create a fresh folder from this package. Use a clean Python 3.12 environment with internet access for the public sources. The recorded run used Windows x64, Python 3.12.14 and the CPU ONNX runtime. No API, GPU or paid service is required. The model downloads and original corpora stay outside the distributable archive. Use a CPU with AVX2 support.
1. python -m pip install -r requirements.txt
2. python fetch.py
3. python encode_data.py
4. python fit.py material sharc contract
5. python evaluate.py material sharc contract
6. python supplement.py
7. python controls.py
8. python sensitivity.py
9. python span_check.py
10. python verify.py

Run from this directory. Output CSVs are included. Re-running replaces these outputs, so use a fresh copy. encode_data.py reuses any existing .npy cache. A fresh extraction contains no cache. Results may vary slightly across CPU kernels, packages and floating point implementations, particularly for close score ties. sources.json checks each input digest before training. If an upstream file changes, verify the historical version before comparing. SHA256.txt covers delivered evidence other than itself. verify.py checks numerical consistency, not external ground truth.

## Inputs and rights
- ShARC, Saeidi et al. (2018), https://sharc-data.github.io/data.html, CC BY-SA 3.0 https://creativecommons.org/licenses/by-sa/3.0/. ShARC-derived CSVs (original identifiers, remapped responses, computed scores and decisions) are distributed under CC BY-SA 3.0. No endorsement implied.
- ContractNLI, Koreeda and Manning (2021), https://stanfordnlp.github.io/contract-nli/, CC BY 4.0 https://creativecommons.org/licenses/by/4.0/. Derived label and retrieval tables identify hypothesis pairs and add model scores and actions. Rights in individual contracts may differ. Full texts are not included.
- Model cards https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2 and https://huggingface.co/cross-encoder/nli-MiniLM2-L6-H768 . Recorded repository heads 1110a243fdf4706b3f48f1d95db1a4f5529b4d41 and b95119ce93d3e065de6214e38cd4a97b0f2f2c6d. The file digests, rather than the mutable main branch name, identify the downloads.
- https://eur-lex.europa.eu/eli/dir/2011/65/oj and https://eur-lex.europa.eu/eli/dir_del/2015/863/oj . Only a historical DEHP scenario is implemented. The code cannot assess real products.
- scope.csv and challenge.csv preserve pilot training and development files. Only text and scope enter fit.py. materials.txt lists the 60 additional descriptions and intended O/M/U labels in material_prob.csv order. OpenAI Codex assisted with the formulations and classifications. It is not an independent reviewer.

## Reading the outputs
*_classes.csv contains exact-class metrics. *_prob.csv contains held-out scores and the class key. *_decisions.csv expands each test record, records reference and predicted actions, scores and binary selected flags by budget. *_metrics.csv records selective errors, unsupported material actions and misses (those last two fields do not apply to the external tasks). *_paired.csv contains changes in percentage points, paired bootstrap intervals and the number entering the automatic set. Scores are sorted before taking a batch quota, without consulting gold labels. Material row order is five dates then four concentrations per description. Review is R, inactive N, within P and over F.
retrieval.csv lists zero-based predicted span indices and any-hit flags. Gold counts of zero are excluded from hit rates. overlap.csv reports a post hoc check excluding ShARC overlaps. additional.csv and controls.csv are exploratory. control_predictions.csv retains the row-level audit of the lookup equivalence. Hard BM25 and dictionary scores tie, so hash ordering can affect counts. If a tied budget forces an unresolved prediction, these controls default to ordinary scope. The NLI supplement normalizes entailment probabilities over three hypotheses and uses the strongest admissible class in the transition. Its zero-shot scope label can be U even where a forced decision is evaluated.

## Scope of inference
protocol.md records the internal primary plan before new outcomes. Application of the specific date-first control, NLI, dictionary and BM25 comparisons and overlap analyses was exploratory. No payment or API key was used. External corpora test action aggregation in other domains. Real supplier validation, independent product classification and a blinded language-model trial remain absent.

The exploratory span_check.py resamples 123 documents for paired top-three evidence-hit differences. The third-party data are fetched separately. The optional Review_kit in the full archive contains no model results. The three files in that kit were generated after evaluation and are not additional test observations.
