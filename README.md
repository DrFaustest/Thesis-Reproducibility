# Thesis reproducibility companion

**Auditable Knowledge Tracing with a Temporal Heterogeneous Student Knowledge Map**  
Scott Faust, M.S. thesis, University of Nebraska at Omaha, December 2026.

This companion contains aggregate result tables and a standalone verifier. It does not include raw learner responses, learner IDs, per-event predictions, model weights, private archives, or prior project history.

| File | Rows | Contents |
| --- | ---: | --- |
| data/joint_configuration_means.csv | 77 | Configuration-level means across fitting seeds (Supplement S1). |
| data/joint_configuration_seeds.csv | 231 | Three fitting-seed rows per configuration (S1). |
| data/three_source_seeds.csv | 240 | Seed-level metrics by source, panel and pipeline (S2). |

Run `python verify_tables.py` (Python 3.10+, standard library only). It checks the file hashes, row counts, unique keys, metric ranges and rounded grid means. It does not retrain models or independently validate the underlying studies. Precision matches the supplement. Fitting seeds and overlapping panels are not independent populations.

E = EdNet, F = FoundationalASSIST, X = XES3G5M. G and L indicate the general and long panels. See the supplement for code definitions and selection and exposure qualifications. Dataset access and redistribution remain subject to provider terms; no dataset access is granted by this repository.
