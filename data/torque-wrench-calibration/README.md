# Transcat torque-wrench calibration — 2026-10-07

The complete, unmodified two-page PDF certificate is preserved as `Transcat Calibration report 2026-10-07.pdf`. Certificate 1133405 identifies the SOARFLY 220 N·m wrench, serial 20260702093, used in the PETG study. Calibration was performed clockwise on 2026-10-07 using procedure CP-15.

`transcat-calibration-2026-10-07.ods` contains four sheets:

- **Notes:** provenance, certificate conditions, uncertainty statement, instrument status and model interpretation (in French).
- **Donnees_certificat:** all 27 individual readings and nine printed averages, including nominal values, tolerance limits, As Found, As Left, out-of-tolerance markers and source page numbers.
- **Modele_3_25:** formula-linked data, linear correction, predictions, residuals and fit statistics for the 18 individual As Found readings at nominal torques 3, 5, 10, 15, 20 and 25 N·m.
- **Resultats_PETG:** original experimental indications, formula-based corrected values before and after rounding, and unchanged result types.

`calibration-as-found.csv` is the same complete transcription for programmatic use. Rows marked `avg` reproduce the certificate's rounded means; they are not additional independent measurements. As Found and As Left values are identical throughout the certificate. Points at 44, 132 and 220 N·m are retained but excluded from the fit.

## Linear correction

Unweighted ordinary least squares, with a free intercept, fits nominal reference torque against the instrument indication:

**T_corrected = 1.00714625141646 × T_indicated + 0.209242607011005 N·m**

- R²: **0.9999782736**
- RMSE (divisor n): **0.036603 N·m**
- Maximum absolute residual: **0.071463 N·m**
- Maximum absolute relative residual, divided by the corrected value: **2.440212%**, at an indication of 2.7 N·m (corrected 2.928537 N·m, reference 3 N·m).
- Residual standard deviation (divisor n−2): **0.038824 N·m**

The domain 3–25 N·m refers to nominal reference torque; observed indications span 2.7–24.6 N·m. The response fit is also reported in the workbook: T_indicated = 0.9928828829 × T_nominal − 0.2074774775 N·m. The correction is fitted directly in the intended prediction direction; it is not the algebraic inverse of the response regression.

The certificate reports **Out of Specifications** as received and **Out of Specifications, limited use** as returned. It states an expanded uncertainty of ±1% of reading, k=2, approximately 95% confidence, and TUR 1:1 as requested by the client. The residual statistics characterize this fit and are not a complete measurement uncertainty budget or evidence that the instrument meets its ±1% specification. The laboratory notes that the adjustment procedure could not be found.

## Retrospective correction of the publication results — 2026-10-14

At the author's request, the 12 experimental indications were corrected using the equation above. The English Google Docs manuscript and the French manuscript in this repository now present only the corrected experimental results. Calibration chronology, the correction model, residuals and uncertainty discussion are documented here, rather than in the publication. Original indications remain unchanged in `../torsional-screening-results.csv`; a new `corrected_peak_torque_Nm` column provides the published values. `experimental-correction-audit.csv` records the original, unrounded corrected and published values and the additive correction for each assembly. Video displays and historical verification records have not been altered.

| Assembly | Original indication (N·m) | Published corrected value (N·m) |
|---|---:|---:|
| PUG-A | 5.4 | 5.6 |
| PUG-B | 3.0 | 3.2 |
| TBI-A | 9.8 | 10.1 |
| TBI-B | 7.0 | 7.3 |
| JBW-A | 16.1 | 16.4 |
| JBW-B | 11.8 | 12.1 |
| EP5-A | 18.6 | 18.9 |
| EP5-B | 12.8 | 13.1 |
| CAR-A | 20.4 | >20.8 |
| CAR-B | 20.5 | >20.9 |
| CAE-A | 20.9 | >21.3 |
| CAE-B | 20.8 | >21.2 |

The `>` symbols preserve the original lower-bound interpretation; they do not represent new bond-failure observations. The substrate-limited EP5-A result remains substrate-limited. Corrections use the coefficients at full saved precision, followed by decimal rounding to the nearest 0.1 N·m (half up), without intermediate rounding. Rounding a lower bound follows the manuscript's reporting precision; it does not establish an exact threshold with zero uncertainty. The French descriptive means are computed from unrounded corrected values: PUG 4.4, TBI 8.7, JBW 14.3 and EP5 16.0 N·m after rounding. These are descriptive peaks and are not necessarily mean bond-failure torques; no CA mean is introduced. The English manuscript continues to avoid mean comparisons.

### Chronology and stability assumption

The internal functional verification is dated 2026-09-22. The laboratory calibration on 2026-10-07 occurred after the experimental measurements. Retrospective application assumes that the same wrench retained a sufficiently stable response between the experiments and laboratory receipt, with comparable direction and indication mode. The certificate establishes the response as received, not the response at the earlier experiment date. Stability, absence of intervening shocks or adjustments, and equivalence of static calibration to peak-hold experimental loading are assumptions, not verified findings. The identical As Found and As Left data and the laboratory's inability to find an adjustment procedure do not prove earlier stability. The internal verification is a separate historical check with different reference and loading uncertainties; it does not demonstrate a stable correction curve.

### Uncertainty and scope

The certificate's ±1% expanded uncertainty (k=2, approximately 95%) describes the laboratory calibration, not the combined uncertainty of the PETG experiment. Interpreted as stated, its associated standard relative uncertainty is approximately 0.5%; the certificate does not provide enough detail to reconstruct correlations across calibration points. Do not divide this component by the square root of the 18 readings as if all reference uncertainties were independent.

The model RMSE of 0.036603 N·m, residual standard deviation of 0.038824 N·m and maximum residual of 0.071463 N·m describe observed fit discrepancies. The 2.440212% maximum relative residual uses the corrected value as denominator and occurs at the lowest indication. Neither this percentage nor the very high R² is a complete uncertainty interval or a demonstrated accuracy specification. The fitting sheet reports signed relative residuals using the same denominator.

A full uncertainty evaluation would need the calibration uncertainty and covariance, uncertainty of fitted coefficients, model inadequacy, experimental indication repeatability, possible drift between testing and calibration, display quantization, and differences in loading rate, peak capture and setup. For a uniformly distributed 0.1 N·m display step, the indication quantization alone corresponds to a standard uncertainty of 0.1/√12 ≈ 0.0289 N·m, multiplied by the model slope when propagated to corrected torque. Overlapping contributions already represented by calibration repeatability or residuals must not be counted twice. No combined or expanded uncertainty for the corrected PETG results is claimed here; no stability uncertainty was quantified. The correction compensates the observed calibration bias under the stated assumptions but leaves the certificate's out-of-specification status unchanged.

### Manuscript changes

The abstract, results table, individual result descriptions and conclusions were synchronized with the corrected values. Statements describing publication results as instrument indications were changed to applied torque in the English manuscript. The vendor's 1% accuracy wording was removed from both publication versions to avoid presenting it as established experimental accuracy. The French publication's historical verification discussion was removed; it remains in the repository's internal verification report. Other failure observations, specimen geometry, printing parameters and qualitative conclusions were preserved.

## Reproduction and verification

Run `python3 data/torque-wrench-calibration/correct_experimental_data.py` to regenerate the experimental corrected column and audit CSV from the preserved indications. Then run `python3 data/torque-wrench-calibration/build_workbook.py` from the repository root. The workbook script uses the Python standard library and LibreOffice to create the calibration CSV and an ODS with recalculated, editable formulas. These scripts overwrite their generated outputs; they do not edit the manuscripts.

The saved PDF was checked byte-for-byte against the supplied file. The workbook's formulas were checked for errors, and the correction coefficients and all 18 predictions were independently verified using NumPy least squares.
