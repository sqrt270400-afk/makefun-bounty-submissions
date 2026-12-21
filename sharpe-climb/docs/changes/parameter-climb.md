# Parameter climb: anchor weight, drift horizon, and the CBBTC drift restoration

This change combines a parameter search over the shared strategy with one
forecast correction.

- Anchor slot weight ANCHOR_W 0.35 -> 3.0, with OUTER_HEAD_W 0.3 -> 0.165,
  RAW_HEAD_W 0.5 -> 0.275, SYM_DEPTH_BETA 2.5 -> 7.5, DIAG_BETA 2.3 -> 0.8,
  DIAG_BETA_POW 1.2 -> 1.44, STEP_INIT 0.8 -> 0.352, STEP_DAY 0.88 -> 1.27,
  HEAD_ANCHOR 0.2 -> 0.128, FACTOR_PEN 2.0 -> 1.68, INIT_L2 2.8 -> 3.36,
  COV_SHRINK 0.25 -> 0.3, L2_EXIT_MULT 0.35 -> 0.28, SP_HL 96 -> 138,
  FSTAT_MOD 0.15 -> 0.18, STRONG 1.35 -> 1.62, CM_BASE 0.08 -> 0.096,
  SP_TILT 1.2 -> 4, BAND_NEG_GUARD 1.5 -> 1.8, STRESS_HOLD 0.28 -> 0.336,
  STRESS_AVERSION 1.3 -> 1.56, drift-phases YEAR -> 10500.
- Horizon and cost tuning: FADING 0.0005 -> 0.004, AVERSION 38 -> 32,
  HOLD 67 -> 58, WIND_DOWN 100 -> 400, GROSS_BONUS 4.1e-5 -> 5e-5,
  AHEAD 100 -> 160, QP_MS 24h -> 30h, MOM_DAMP 0.55 -> 0.75,
  REFERENCE 55 -> 90, CHAL_GAMMA 3.5 -> 2.5, REF_STRESS 0.38 -> 0.35,
  JS_MULT 1.35 -> 1, BAND 1.4 -> 4.
- In joint-book forecast(), scale the CBBTC drift by 2.5: `drift[0] *= 2.5`.
  CBBTC is the low-beta, low own-volatility, cheapest-fee leg; the posterior
  drift, scaled by own volatility and the cost hurdle, understates it.
- Seven strategy files change: challenger.js, drift-phases.js, execution.js,
  index.js, joint-book.js, pair.js, risk.js. A full file ablation from this
  blend found that reverting the volatility.js and drift.js edits leaves the
  blend at least as strong, so both are left at head.

On the public sample the candidate Sharpe is 7.9334 against the head 6.7001:
paired delta 1.2333, path-clustered SE 0.2046, t 4.3900, accepted. The cost
stress doubles: delta 1.2937 still positive. On ten rotated-start samples
the previous 8-edit form gave mean delta 0.851 (min 0.751, max 1.004).
