---
title: Vibe coding with rigor
date: 2026-05-08
tags: vibe-coding, learning, reflection
---

Spent the weekend pushing on the vancomycin tool — specifically the AUC calculation path with the trough-AUC divergence cases. Three observations stand out.

## The validation suite is the difference

Before I built the 540-patient validation suite, I had no idea what the tool was actually doing in the edge cases. The math looked right. The implementation looked right. But I couldn't tell whether the answer for a patient with ARC and a CrCl of 180 was meaningfully different from a patient with normal renal function.

The suite changed that completely. Now when I make a change, I can see exactly which strata move, by how much, and whether the change is improving or breaking something.

> Vibe coding without a validation harness is just hoping. With one, it's actually working.

## The clinical scenarios are doing work

Every time I add a new scenario, I learn something. The two cases that really earn their keep:

- **Trough low, AUC therapeutic.** False escalation risk. The pharmacist sees the low trough and pushes the dose. AUC says don't. Validation suite says this happens in roughly 14% of cases.
- **Trough normal, AUC toxic.** Missed toxicity. The pharmacist sees a reassuring trough and stays the course. AUC says trouble. About 8% of cases.

Going to keep adding scenarios as I find them in clinic.

## Phase 2 is going to need real Bayesian

The current bisection approach to Kel fitting is fine for two levels. For the next-level use cases — single-level estimation, individualization from population priors — I need actual Bayesian inference. The plan:

```
Priors:    Buelga 2005 (1-comp, validated 40–200 kg)
           Goti 2018 (2-comp, HD-aware variant available)
Optimizer: Burton-style objective function minimizer
Output:    Posterior estimates of CL and Vd with credible intervals
```

That's the next thing.
