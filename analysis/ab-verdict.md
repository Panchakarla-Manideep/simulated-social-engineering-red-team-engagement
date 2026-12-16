# A/B Verdict — Meridian Outfitters (Day 8)

## 1. Observed Submit Rates
- Lure A (finance-themed): 15.0% (9 / 60)
- Lure B (gitlab-themed): 10.0% (6 / 60)
- Absolute gap: 5.0 percentage points numerically higher for Lure A.

## 2. Two-Proportion Z-Test
- Raw inputs from funnel.json:
  - Lure A: 9 submissions out of 60 targets -> p_A = 9/60 = 0.1500
  - Lure B: 6 submissions out of 60 targets -> p_B = 6/60 = 0.1000
- Pooled proportion (under null hypothesis):
  - p_pool = (9 + 6) / (60 + 60) = 15 / 120 = 0.1250
- Standard error of the difference:
  - SE = sqrt(0.1250 * 0.8750 * (1/60 + 1/60)) = sqrt(0.003646) = 0.0604
- Z-score:
  - z = (0.1500 - 0.1000) / 0.0604 = 0.83
- Interpretation: The observed gap is only 0.83 standard errors from zero, well within normal random variation.

## 3. Significance Verdict
- |z| = 0.83, which is < 1.96.
- The observed 5.0 percentage-point gap is **NOT statistically significant** at the 5% level.
- We cannot reject the null hypothesis that both lures have the same underlying submit rate.

## 4. Sample Size Needed for Detection
- Using N ~= (2 * (1.96 + 0.84)^2 * p_pool * (1 - p_pool)) / delta^2 for 80% power at 5% significance:
  - N ~= (2 * 7.84 * 0.1250 * 0.8750) / (0.05)^2 = 1.715 / 0.0025 = ~686 targets per lure.
- Our sample of N = 60 per lure is far too small to reliably detect a 5-point difference.

## 5. Operational Recommendation
- **Verdict: No winner — not enough evidence to prefer either lure.**
- Although Lure A (finance) had a higher raw submit rate (15.0% vs 10.0%), the difference is not statistically significant and cannot be separated from random variation at N = 60.
- Defensively, Meridian Outfitters should address both attack vectors (dual-approval controls for vendor invoice changes and MFA/CI-alert awareness for engineering) rather than optimizing training around one lure alone.
