# Finite centered fourth moment diagnostic (not a theorem)

Run `node C3-F4-finite-diagnostic.js` from this folder. The script evaluates the actual divisor count with all unit masks on q in [A²,2A²), a in [A,2A), l in [1,tJ], t=J≈A^(1/3). It computes high part by the exact low Fourier projection via Möbius inversion, using exact integer counts and double-precision rational coefficient accumulation. Independent AI audit confirms the projection formula. Finite tests may find counterexamples but cannot establish an asymptotic bound.

| A | t=J | Tested units z | variance/(QJ) | fourth/(QJ²) |
|---:|---:|---|---:|---:|
|125|5|1, 4, 2|0.33414–0.34194|0.42093–0.43445|
|343|7|1, 6, 2|0.35904–0.36091|0.47968–0.48292|
|729|9|1, 8, 2|0.31132–0.31164|0.35383–0.35783|
|1000|10|1, 9, 3|0.23072–0.23143|0.18527–0.18698|

No growing outlier is visible in these modest-scale cases. Independently sampled shifted and negative l intervals and skew moduli also produced fourth/(QJ²) between approximately 0.179 and 0.826 (separate agent checks). No counterexample has been found, but the full finite-interval F4 conjectural estimate in C3-229 remains OPEN. The data are a falsification diagnostic, not evidence sufficient to assert a proof or fit an exponent.
