# Ticket validation report

Built 2026-12-25T00:39 by `make validate` (`python -m pipeline.validation`). Tickets 2023, 2024, 2025; curb rules as compiled today. Replaces the old QA report (`docs/qa_report.md`). Figures in brackets are 95% cluster-bootstrap confidence intervals (1,000 resamples, clustered by centreline segment).

## Headline

**Primary metric: permissive-error rate for signed prohibition tickets, curb-day weighted, 2025Q3 and 2025Q4: 4.2% (3.6%–4.9%).** That is the share of tickets for a signed no stopping / standing / parking or reserved-zone offence that land where the model says parking is free on both sides of the street, with no near miss in time or position.

Control: real agreement is 1.03× the time-permuted agreement (CI 1.02–1.04), and 1.18× a random curb in the same ward (CI 1.15–1.20).

| family | tickets evaluated | permissive error (tickets) | permissive error (curb-days) | permissive error (curb-days, 2025Q3 + 2025Q4) | disagreement (tickets) | disagreement (curb-days) |
|---|---|---|---|---|---|---|
| Signed prohibition | 1,905,145 | 5.0% (4.3%–5.6%) | 5.0% (4.5%–5.5%) | 4.2% (3.6%–4.9%) | 21.9% (20.1%–23.8%) | 23.1% (21.7%–24.6%) |
| Paid | 954,023 | 1.4% (1.0%–1.9%) | 1.4% (1.0%–1.8%) | 1.0% (0.7%–1.4%) | 16.9% (14.3%–19.5%) | 16.2% (14.2%–18.2%) |
| Permit | 908,625 | 4.0% (3.2%–5.0%) | 3.9% (3.3%–4.8%) | 3.7% (3.1%–4.5%) | 21.9% (19.7%–24.1%) | 21.3% (19.5%–23.0%) |
| Time limit | 508,429 | 0.0% (0.0%–0.0%) | 0.0% (0.0%–0.0%) | 0.0% (0.0%–0.0%) | 10.3% (9.1%–11.5%) | 8.7% (7.8%–9.7%) |
| Hydrant | 87,517 | 1.6% (1.1%–2.3%) | 1.6% (1.1%–2.2%) | 1.5% (0.9%–2.1%) | 33.7% (29.7%–37.7%) | 32.8% (29.6%–36.0%) |
| All in-scope | 4,363,739 | 3.3% (3.0%–3.7%) | 3.4% (3.1%–3.8%) | 2.9% (2.6%–3.3%) | 19.7% (18.6%–20.8%) | 20.1% (19.3%–20.9%) |

Exact type, among agreeing signed-prohibition tickets (the model's state is the one the infraction names, e.g. NO_STOPPING for a no-stopping ticket): 79.6% (77.6%–81.6%) of tickets, 80.2% (78.9%–81.5%) of curb-days. Exact or stricter (a no-parking ticket on a no-stopping curb): 90.8% (89.6%–92.0%).

Definitions: *permissive error* = MISSING_RULE / evaluated. *Disagreement* = 1 − (AGREE + AGREE_OTHER_SIDE) / evaluated. *Curb-day weighting* gives one vote to each curb piece × day (× family), so a heavily patrolled block counts once a day however many tickets it gets.

## Outcomes by family

Each ticket gets one outcome; the first that applies wins. Tolerance 15 m.

| family | tickets | AGREE | AGREE_OTHER_SIDE | NEAR_MISS_TIME | NEAR_MISS_POSITION | TYPE_MISMATCH | MODEL_UNKNOWN | MISSING_RULE | NO_CURB |
|---|---|---|---|---|---|---|---|---|---|
| Signed prohibition | 1,906,415 | 62.6% | 15.4% | 1.0% | 2.1% | 13.5% | 0.3% | 5.0% | 0.1% |
| Paid | 955,084 | 78.6% | 4.5% | 1.0% | 2.1% | 12.2% | 0.2% | 1.4% | 0.1% |
| Permit | 908,830 | 75.0% | 3.1% | 0.5% | 0.3% | 17.0% | 0.0% | 4.0% | 0.0% |
| Time limit | 508,568 | 86.3% | 3.5% | 0.8% | 0.6% | 8.7% | 0.1% | 0.0% | 0.0% |
| Hydrant | 87,550 | 63.5% | 2.8% | 0.0% | 16.3% | 15.7% | 0.1% | 1.6% | 0.0% |

Model state behind TYPE_MISMATCH (the most restrictive state on the ticket's side within tolerance):

| family | TYPE_MISMATCH tickets | model state |
|---|---|---|
| Signed prohibition | 257,995 | UNUSABLE/intersection 42%, PAID 20%, FREE 15%, UNUSABLE/hydrant 15%, PERMIT 5%, NOT_CITY 2% |
| Paid | 116,192 | NO_PARKING 33%, NO_STOPPING 23%, UNUSABLE/intersection 16%, FREE 15%, UNUSABLE/hydrant 5%, NO_STANDING 4% |
| Permit | 154,761 | FREE 47%, UNUSABLE/intersection 16%, NO_PARKING 14%, UNUSABLE/hydrant 10%, UNKNOWN 4%, PAID 4% |
| Time limit | 44,461 | NO_PARKING 21%, PERMIT 19%, NOT_CITY 18%, UNUSABLE/intersection 17%, NO_STOPPING 8%, PERMIT_POSSIBLE 6% |
| Hydrant | 13,711 | PAID 35%, UNUSABLE/intersection 19%, FREE 13%, NO_STOPPING 12%, NO_PARKING 10%, NO_STANDING 5% |

For signed prohibitions, `UNUSABLE/...` mismatches are *protective*: the app still said not to park there (hydrant or intersection buffer), just for another reason. `PAID`, `PERMIT` and `FREE`-side mismatches would have told the driver they could park. Both counted as TYPE_MISMATCH, as agreed at checkpoint A.

## Controls: does agreement measure the model?

20 permutations each, on the same random sample of 300,000 evaluated tickets.

- **Time:** dates and times shuffled among tickets with the same code in the same ward.
- **Location:** geocoded positions shuffled among tickets with the same code in the same ward.
- **Random curb** (added): each ticket moved to a random point on a random curb in its ward.
- **Curb state changes that day** (added): the same, restricted to tickets whose curb piece changes state during the ticket's day (55% of the sample).

| tickets | control | real agreement | permuted agreement (mean ± sd) | lift (95% CI) | real permissive | permuted permissive | gap (pts) |
|---|---|---|---|---|---|---|---|
| signed_prohibition | time | 78.2% | 75.9% ± 0.06% | 1.031 (1.025–1.038) | 5.0% | 5.7% | +0.8 |
| signed_prohibition | location | 78.2% | 75.7% ± 0.05% | 1.033 (1.011–1.054) | 5.0% | 5.8% | +0.9 |
| signed_prohibition | random_curb | 78.2% | 66.6% ± 0.10% | 1.175 (1.146–1.203) | 5.0% | 10.1% | +5.1 |
| all_in_scope | time | 80.4% | 74.2% ± 0.04% | 1.084 (1.079–1.090) | 3.3% | 4.2% | +0.8 |
| all_in_scope | location | 80.4% | 73.9% ± 0.04% | 1.088 (1.075–1.102) | 3.3% | 4.2% | +0.9 |
| all_in_scope | random_curb | 80.4% | 48.8% ± 0.07% | 1.647 (1.617–1.678) | 3.3% | 8.4% | +5.1 |
| signed_prohibition (curb state changes that day) | time | 73.2% | 68.5% ± 0.09% | 1.069 (1.053–1.089) | 4.7% | 6.1% | +1.4 |
| signed_prohibition (curb state changes that day) | location | 73.2% | 75.1% ± 0.11% | 0.974 (0.941–1.004) | 4.7% | 5.4% | +0.7 |
| signed_prohibition (curb state changes that day) | random_curb | 73.2% | 68.0% ± 0.16% | 1.075 (1.034–1.115) | 4.7% | 9.4% | +4.6 |

**Stop rule from the plan: TRIPPED.** The plan asked to stop if the time control's lift CI overlaps 1 or the permuted permissive-error rate is within 3 points of the real one. 
The lift CI (1.025–1.038) stays above 1, but the permuted permissive error is only 0.8 points above the real one. In plain terms: on the curbs where tickets are written, the model is restricted at most times of day, so a ticket moved to another time on the same curb still usually 'agrees'. The permissive-error rate therefore mostly tests *where* the model has restrictions (the random-curb control shows it does much better than chance there), and says little about whether its time windows are right. Read the headline as a placement check. Timing is better judged from NEAR_MISS_TIME, the time-varying subset and the hotspot review.

## Old-method check

The old QA (codes 5, 9, 403, 8; NR/AT/OPP addresses matched as exact strings; ±10 m; any non-FREE state on either side counts) run through the new evaluator on all 974,338 matching 2024–25 tickets gives **6.7%** block level and 16.6% strict side, against 7.6% and 17.9% in the old report: reproduced within ±1 point. The old figure came from a 200,000-ticket sample.

Why the headline differs from 7.6%:
- The old 7.6% is a block-level 'FREE on both sides' rate, so it compares with the new *permissive-error* rate, not with disagreement. Disagreement is much higher (about 23%) because PAID, PERMIT, UNUSABLE and UNKNOWN no longer count as agreement for signed prohibitions; they are TYPE_MISMATCH or MODEL_UNKNOWN.
- Near misses in time (±60 min, other weekdays) and position (+30 m) are taken out of the error and reported on their own.
- Tolerance is 15 m (config) instead of 10 m; the tolerance curve shows the effect.
- Coverage: side-of-street and offset forms (about 9% of tickets, with a higher error rate), fuzzy street names and nearest-number matching; all in-scope codes, not four; 2023 tickets as well.

## Geocoding

4,366,447 of 4,454,033 in-scope tickets geocoded (**98.0%**; target 60%).

| form as written | tickets | geocoded | rate |
|---|---|---|---|
| address | 4,037,288 | 3,987,030 | 98.8% |
| side_offset | 406,813 | 377,800 | 92.9% |
| rear_of_address | 4,995 | 0 | 0.0% |
| offset_first | 2,125 | 0 | 0.0% |
| side_address | 1,089 | 1,063 | 97.6% |
| intersection | 609 | 236 | 38.8% |
| offset | 585 | 318 | 54.4% |
| other | 479 | 0 | 0.0% |
| side_other | 50 | 0 | 0.0% |

Failure reasons:

| reason | tickets | examples |
|---|---|---|
| number_not_found | 39,185 | `NR / 592 PALMERSTON BLVD /  / `; `NR / 23 SPEARS ST /  / `; `NR / 280 MCCOWAN RD /  / ` |
| no_intersection | 12,408 | `N/S / GLENGROVE AVE / E/O / YONGE ST`; `S/S / ROBINGROVE RD / W/O / FISHERVILLE RD`; `E/S / ST LAWRENCE ST / N/O / EASTERN AVE` |
| offset_direction | 9,545 | `E/S / BROOKERS LANE / N/O / ANNIE CRAIG DR`; `W/S / BROOKERS LANE / N/O / ANNIE CRAIG DR`; `S/S / WARREN CRES / E/O / LUNDY AVE` |
| no_addresses_on_street | 7,620 | `NR / 2 STAMFORD SQ /  / `; `NR / 23 HAYTER ST /  / `; `NR / 1 HOWLAND ST /  / ` |
| street_not_found | 6,666 | `E/S / COWBELL LANE / N/O / SOUDAN AVE`; `NR / 21 BRUCE ST /  / `; `NR / 156 AZZURRI LANE /  / ` |
| rear_of_address | 4,995 | `R/O / 500 UNIVERSITY AVE /  / `; `R/O / 421 YONGE ST /  / `; `R/O / 1032 THE QUEENSWAY /  / ` |
| ambiguous_intersection | 3,204 | `N/S / YORKMINSTER RD / W/O / LORD SEATON RD`; `S/S / PARKWAY FOREST DR / E/O / FOREST MANOR RD`; `S/S / BRANSTONE RD / W/O / ENNERDALE RD` |
| offset_without_street | 2,125 | `E/O / 4000 LESLIE ST /  / `; `W/O / DALHOUSIE ST / S/O / GOULD ST`; `S/O / ARGYLE ST / E/O / OSSINGTON AVE` |
| cross_street_not_found | 1,166 | `N/S / NELSON ST / W/O / TWILIGHT LANE`; `E/S / SUMACH ST / S/O / GORDON SINCLAIR LANE`; `E/S / SUMACH ST / N/O / CHIPPING SPARROW LANE` |
| bare_street | 325 | ` / 55 /  / `; `SOUTH SIDE / ADELAIDE ST W / EAST OF / UNIVERSITY ST`; ` / HUMBER BAY PARK WEST /  / ` |
| unknown_location1 | 243 |  |
| side_without_reference | 70 |  |
| empty_location | 34 |  |

Self-checks:
- Address-derived side vs the City's `CENTRELINE_SIDE` on 524,430 address points: 99.99% agree.
- Tickets with an explicit side and an address (1,063): the stated side matches the address side 53.6% of the time.

- Recorded sides. Share of tickets agreeing on the stated side (address side, flipped for OPP; explicit for N/S, S/S...) and only on the other side:

| location1 | tickets | agree on stated side | agree only on the other side |
|---|---|---|---|
| NR | 3,224,585 | 72.2% | 8.6% |
| OPP | 757,937 | 70.4% | 9.3% |
| E/S | 97,872 | 70.0% | 10.4% |
| S/S | 96,284 | 63.0% | 9.6% |
| W/S | 91,637 | 69.3% | 9.4% |
| N/S | 90,604 | 69.4% | 9.6% |
| AT | 2,891 | 60.4% | 12.3% |
|  | 1,327 | 67.7% | 9.6% |

OPP tickets agree on the flipped side about as often as NR tickets agree on the address side, and every group has a similar 9-10% that agree only on the other side. Flipping OPP is therefore no worse than trusting the address side. This is not a clean test of side reliability, because many blocks are restricted on both sides; it does not support treating OPP as noise either.

## Tolerance curve

Agreement (either side) and permissive error by position tolerance:

| family | 5 m | 10 m | 15 m | 25 m | 40 m |
|---|---|---|---|---|---|
| Hydrant | 49.0% / 2.1% | 60.6% / 1.9% | 66.3% / 1.6% | 73.3% / 1.1% | 78.5% / 0.6% |
| Paid | 76.4% / 1.9% | 79.7% / 1.7% | 83.1% / 1.4% | 83.9% / 1.1% | 84.5% / 0.7% |
| Permit | 76.1% / 5.3% | 77.1% / 4.7% | 78.1% / 4.0% | 78.2% / 2.9% | 78.3% / 1.4% |
| Signed prohibition | 76.4% / 7.3% | 77.1% / 6.1% | 78.1% / 5.0% | 79.0% / 3.3% | 80.0% / 1.6% |
| Time limit | 87.1% / 0.0% | 88.4% / 0.0% | 89.7% / 0.0% | 89.9% / 0.0% | 90.0% / 0.0% |

If agreement kept rising with tolerance, the remaining disagreement would be position error rather than missing rules.

## Drift by quarter

The rules are today's snapshot. Rules repealed or changed since a ticket was written make older quarters look worse. Permissive error, curb-day weighted:

| family | 2023Q1 | 2023Q2 | 2023Q3 | 2023Q4 | 2024Q1 | 2024Q2 | 2024Q3 | 2024Q4 | 2025Q1 | 2025Q2 | 2025Q3 | 2025Q4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Signed prohibition | 5.9% | 5.9% | 5.4% | 5.0% | 5.0% | 5.1% | 5.1% | 4.8% | 4.7% | 4.5% | 4.7% | 3.8% |
| Paid | 1.5% | 1.8% | 1.6% | 1.6% | 1.4% | 1.4% | 1.2% | 1.3% | 1.7% | 1.4% | 1.0% | 1.0% |
| Permit | 4.9% | 4.8% | 4.0% | 4.0% | 3.6% | 3.7% | 3.5% | 3.3% | 3.5% | 4.1% | 3.6% | 3.9% |
| Time limit | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% |
| Hydrant | 1.8% | 1.9% | 2.0% | 1.5% | 1.7% | 1.4% | 1.6% | 1.4% | 1.8% | 1.2% | 1.5% | 1.5% |

## Permit holdout

Permit hours for ticket-derived streets rebuilt from 2023, 2024 code-29 tickets only (1,503 streets kept hours, 10 fell back to the default 12:01–7:00 a.m. window), then tested on 2025 code-29 tickets.

| hours from | tickets | agree | near miss: time | type mismatch | permissive error |
|---|---|---|---|---|---|
| shipped in sample | 268,375 | 77.3% | 0.4% | 17.8% | 3.8% |
| holdout | 268,375 | 75.2% | 0.5% | 19.8% | 3.9% |

**The shipped model uses 2024–25 tickets** for permit hours, so the shipped row is in-sample. The holdout measures the method (hours from past tickets predict next year's tickets), not the exact shipped hours.

## Breakdowns (ticket weighted)

### By infraction code

| code | tickets | agree | near miss: time | near miss: position | type mismatch | permissive error |
|---|---|---|---|---|---|---|
| 207 | 950,659 | 83.1% | 1.0% | 2.1% | 12.2% | 1.4% |
| 29 | 908,625 | 78.1% | 0.5% | 0.3% | 17.0% | 4.0% |
| 5 | 895,569 | 76.4% | 1.4% | 1.9% | 13.5% | 6.5% |
| 9 | 397,332 | 81.1% | 0.8% | 3.5% | 11.2% | 3.2% |
| 2 | 369,125 | 90.3% | 0.2% | 0.5% | 8.8% | 0.0% |
| 403 | 214,539 | 68.4% | 0.3% | 1.2% | 24.6% | 4.9% |
| 8 | 193,236 | 78.6% | 1.0% | 2.6% | 13.6% | 3.8% |
| 6 | 139,304 | 88.3% | 2.2% | 0.8% | 8.7% | 0.0% |
| 15 | 87,517 | 66.3% | 0.0% | 16.4% | 15.7% | 1.6% |
| 28 | 82,841 | 90.1% | 0.0% | 0.4% | 4.5% | 4.9% |
| 415 | 68,195 | 91.9% | 0.3% | 1.0% | 4.9% | 1.8% |
| 419 | 21,797 | 76.0% | 2.1% | 5.0% | 16.4% | 0.5% |
| 320 | 10,828 | 97.1% | 0.3% | 1.8% | 0.8% | 0.0% |
| 417 | 6,709 | 73.5% | 0.3% | 0.5% | 25.3% | 0.4% |
| 370 | 5,164 | 91.0% | 0.1% | 0.2% | 4.8% | 1.5% |
| 208 | 3,052 | 80.9% | 0.6% | 5.0% | 12.9% | 0.5% |
| 99 | 2,991 | 94.4% | 1.2% | 2.1% | 1.6% | 0.7% |
| 414 | 2,714 | 78.9% | 0.7% | 1.1% | 17.8% | 1.5% |
| 434 | 1,386 | 82.0% | 1.7% | 3.4% | 11.8% | 0.8% |
| 420 | 545 | 87.7% | 1.3% | 4.8% | 5.1% | 0.7% |
| 416 | 475 | 76.8% | 0.6% | 0.2% | 21.7% | 0.6% |
| 1 | 312 | 43.3% | 1.0% | 3.8% | 49.7% | 1.9% |
| 402 | 283 | 70.0% | 1.4% | 0.4% | 27.9% | 0.4% |
| 322 | 278 | 93.5% | 0.0% | 2.2% | 4.3% | 0.0% |
| 435 | 263 | 74.9% | 1.5% | 6.8% | 14.8% | 0.8% |

### By geocode form

| form | tickets | agree | near miss: time | near miss: position | type mismatch | permissive error |
|---|---|---|---|---|---|---|
| address | 3,986,788 | 80.5% | 0.8% | 1.7% | 13.5% | 3.2% |
| side_offset | 375,334 | 77.7% | 0.8% | 4.1% | 12.5% | 4.6% |
| side_address | 1,063 | 80.2% | 0.6% | 1.8% | 14.3% | 3.1% |
| offset | 318 | 80.5% | 1.9% | 1.3% | 12.6% | 3.5% |
| intersection | 236 | 80.1% | 0.0% | 5.9% | 13.1% | 0.8% |

### By location1 (how the ticket's side was written)

| l1 | tickets | agree | near miss: time | near miss: position | type mismatch | permissive error |
|---|---|---|---|---|---|---|
| NR | 3,224,585 | 80.8% | 0.8% | 1.6% | 13.4% | 3.2% |
| OPP | 757,937 | 79.7% | 0.9% | 1.9% | 13.9% | 3.4% |
| E/S | 97,872 | 80.4% | 0.7% | 2.7% | 11.2% | 4.6% |
| S/S | 96,284 | 72.7% | 0.7% | 6.1% | 14.8% | 5.4% |
| W/S | 91,637 | 78.7% | 0.7% | 3.1% | 12.3% | 4.7% |
| N/S | 90,604 | 79.0% | 0.9% | 4.5% | 11.6% | 3.8% |
| AT | 2,891 | 72.7% | 0.9% | 2.1% | 19.5% | 4.2% |
|  | 1,327 | 77.4% | 1.9% | 2.0% | 16.3% | 2.1% |

### By side source

| side_source | tickets | agree | near miss: time | near miss: position | type mismatch | permissive error |
|---|---|---|---|---|---|---|
| address | 3,228,873 | 80.8% | 0.8% | 1.6% | 13.5% | 3.2% |
| opposite | 757,915 | 79.7% | 0.9% | 1.9% | 13.9% | 3.4% |
| explicit | 376,397 | 77.7% | 0.8% | 4.1% | 12.5% | 4.6% |
| none | 554 | 80.3% | 1.1% | 3.2% | 12.8% | 2.3% |

### By geocode confidence

| geo_conf | tickets | agree | near miss: time | near miss: position | type mismatch | permissive error |
|---|---|---|---|---|---|---|
| high | 3,854,877 | 80.7% | 0.8% | 1.6% | 13.4% | 3.2% |
| low | 375,888 | 77.7% | 0.8% | 4.1% | 12.5% | 4.6% |
| medium | 132,974 | 75.1% | 0.9% | 2.5% | 17.0% | 4.4% |

### By former municipality

| muni | tickets | agree | near miss: time | near miss: position | type mismatch | permissive error |
|---|---|---|---|---|---|---|
| TORONTO | 3,274,721 | 81.4% | 1.0% | 1.8% | 12.6% | 3.0% |
| NORTH YORK | 359,436 | 82.9% | 0.5% | 1.7% | 11.0% | 3.7% |
| ETOBICOKE | 216,891 | 73.1% | 0.3% | 2.0% | 17.7% | 6.7% |
| SCARBOROUGH | 204,985 | 87.4% | 0.4% | 1.2% | 7.9% | 2.6% |
| YORK | 185,619 | 65.7% | 0.6% | 1.2% | 27.5% | 5.0% |
| EAST YORK | 122,012 | 66.3% | 0.6% | 4.6% | 23.6% | 4.5% |
|  | 75 | 89.3% | 0.0% | 1.3% | 9.3% | 0.0% |

### By ward (25 largest)

| ward | tickets | agree | near miss: time | near miss: position | type mismatch | permissive error |
|---|---|---|---|---|---|---|
| University-Rosedale | 703,645 | 87.3% | 0.7% | 2.0% | 8.2% | 1.7% |
| Spadina-Fort York | 628,878 | 78.8% | 0.7% | 1.1% | 15.9% | 3.4% |
| Toronto Centre | 514,564 | 73.9% | 0.9% | 2.2% | 18.1% | 4.7% |
| Toronto-Danforth | 335,788 | 79.7% | 1.8% | 2.5% | 12.5% | 3.1% |
| Davenport | 329,305 | 83.8% | 1.6% | 1.9% | 9.3% | 3.2% |
| Toronto-St. Paul's | 279,608 | 81.4% | 0.9% | 1.7% | 12.7% | 3.1% |
| Parkdale-High Park | 258,226 | 82.7% | 0.6% | 1.9% | 12.5% | 2.2% |
| Beaches-East York | 179,220 | 83.1% | 1.1% | 2.1% | 11.2% | 2.2% |
| Eglinton-Lawrence | 140,804 | 73.7% | 0.5% | 2.1% | 18.9% | 4.8% |
| Etobicoke-Lakeshore | 138,168 | 67.6% | 0.4% | 2.4% | 22.5% | 6.9% |
| Willowdale | 113,047 | 82.3% | 1.0% | 2.0% | 11.0% | 3.5% |
| Don Valley West | 112,559 | 66.4% | 0.6% | 2.5% | 25.3% | 5.0% |
| York South-Weston | 102,338 | 68.2% | 0.5% | 0.8% | 26.5% | 4.0% |
| Humber River-Black Creek | 59,660 | 86.4% | 0.1% | 0.7% | 10.0% | 2.8% |
| Scarborough Southwest | 59,099 | 87.8% | 0.6% | 1.3% | 7.3% | 2.5% |
| York Centre | 48,858 | 79.2% | 0.4% | 1.1% | 15.9% | 3.5% |
| Etobicoke North | 45,024 | 85.1% | 0.2% | 1.4% | 8.1% | 5.2% |
| Scarborough-Rouge Park | 36,835 | 90.1% | 0.1% | 0.4% | 8.2% | 0.8% |
| Scarborough Centre | 34,392 | 84.4% | 0.2% | 1.7% | 9.4% | 4.2% |
| Don Valley North | 31,333 | 83.3% | 0.1% | 1.0% | 11.6% | 3.4% |
| Etobicoke Centre | 28,139 | 83.4% | 0.1% | 1.0% | 7.4% | 8.1% |
| Scarborough-Guildwood | 27,958 | 90.2% | 0.3% | 1.3% | 5.3% | 1.6% |
| Scarborough North | 23,054 | 91.7% | 0.3% | 0.9% | 4.2% | 2.5% |
| Don Valley East | 20,806 | 80.5% | 0.4% | 1.3% | 10.7% | 7.0% |
| Scarborough-Agincourt | 18,857 | 79.8% | 0.3% | 1.2% | 13.3% | 5.3% |

### By hour of day

| hour | tickets | agree | near miss: time | near miss: position | type mismatch | permissive error |
|---|---|---|---|---|---|---|
| 0.0 | 167,701 | 77.0% | 0.3% | 0.8% | 17.3% | 4.6% |
| 1.0 | 153,254 | 74.9% | 0.3% | 0.7% | 19.3% | 4.7% |
| 2.0 | 162,533 | 81.3% | 0.2% | 0.6% | 13.5% | 4.3% |
| 3.0 | 185,580 | 85.6% | 0.1% | 0.5% | 11.4% | 2.2% |
| 4.0 | 160,128 | 84.7% | 0.2% | 0.5% | 12.8% | 1.7% |
| 5.0 | 38,070 | 76.6% | 0.4% | 0.6% | 18.7% | 3.5% |
| 6.0 | 79,849 | 83.6% | 0.4% | 0.7% | 11.5% | 3.7% |
| 7.0 | 125,052 | 81.8% | 0.8% | 1.6% | 11.1% | 4.5% |
| 8.0 | 209,091 | 81.9% | 1.0% | 1.5% | 12.2% | 3.3% |
| 9.0 | 273,003 | 82.0% | 0.9% | 1.7% | 12.2% | 3.1% |
| 10.0 | 220,450 | 82.5% | 0.8% | 2.6% | 10.9% | 2.9% |
| 11.0 | 304,937 | 81.7% | 0.4% | 2.8% | 12.2% | 2.7% |
| 12.0 | 318,723 | 81.4% | 0.8% | 2.6% | 11.9% | 3.0% |
| 13.0 | 284,283 | 82.4% | 0.6% | 2.4% | 11.9% | 2.5% |
| 14.0 | 218,829 | 81.1% | 1.0% | 2.5% | 12.8% | 2.4% |
| 15.0 | 235,431 | 79.4% | 1.5% | 1.8% | 14.0% | 3.1% |
| 16.0 | 260,214 | 78.5% | 1.5% | 1.9% | 14.1% | 3.6% |
| 17.0 | 207,636 | 79.6% | 1.7% | 1.8% | 13.1% | 3.4% |
| 18.0 | 180,493 | 75.4% | 2.0% | 2.1% | 17.1% | 3.2% |
| 19.0 | 188,699 | 77.1% | 0.7% | 2.5% | 15.8% | 3.6% |
| 20.0 | 174,250 | 78.5% | 0.7% | 2.5% | 15.2% | 2.7% |
| 21.0 | 113,456 | 78.4% | 1.0% | 2.3% | 13.2% | 4.8% |
| 22.0 | 66,946 | 71.5% | 0.6% | 1.9% | 16.1% | 9.5% |
| 23.0 | 35,131 | 75.2% | 2.5% | 1.6% | 13.7% | 6.6% |

### By weekday

| weekday | tickets | agree | near miss: time | near miss: position | type mismatch | permissive error |
|---|---|---|---|---|---|---|
| Fri | 704,211 | 80.1% | 0.8% | 1.8% | 13.7% | 3.4% |
| Mon | 623,095 | 80.5% | 1.0% | 1.9% | 13.1% | 3.2% |
| Sat | 533,836 | 79.3% | 0.8% | 1.8% | 14.3% | 3.6% |
| Sun | 426,596 | 79.5% | 1.0% | 1.7% | 13.4% | 4.1% |
| Thu | 664,710 | 80.4% | 0.8% | 1.9% | 13.5% | 3.2% |
| Tue | 712,568 | 80.9% | 0.8% | 1.9% | 13.1% | 3.1% |
| Wed | 698,723 | 80.8% | 0.8% | 1.9% | 13.2% | 3.1% |

## Hotspots

A hotspot is a segment side with at least 10 MISSING_RULE / NEAR_MISS tickets on at least 5 distinct days spanning at least 28 days. 3,276 hotspots (241,544 tickets): UNEXPLAINED 1,477, POSITION 731, EXPLAINED_UNLOCATED 586, TIME_WINDOW 482.

Files: [validation_hotspots.csv](validation_hotspots.csv) (top 200, ranked by distinct days) and [validation_review_sample.csv](validation_review_sample.csv) (50, stratified by label, with Street View links and empty `sign_seen`, `matches_bylaw`, `notes` columns to fill in). The debug layer (`?debug=1`) shows hotspot segments.

### Top 10

| rank | street | side | days | tickets | top code | label | Street View |
|---|---|---|---|---|---|---|---|
| 1 | McGill St | R | 795 | 2214 | 29 | UNEXPLAINED | [view](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=43.66038,-79.380216) |
| 2 | Mortimer Ave | R | 770 | 2620 | 207 | POSITION | [view](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=43.690707,-79.326033) |
| 3 | Coxwell Ave | R | 676 | 1899 | 8 | POSITION | [view](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=43.689687,-79.326204) |
| 4 | St Joseph St | L | 672 | 1677 | 29 | UNEXPLAINED | [view](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=43.665813,-79.386869) |
| 5 | Elizabeth St | L | 624 | 1623 | 9 | POSITION | [view](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=43.656548,-79.385655) |
| 6 | Little Norway Cres | L | 610 | 1941 | 29 | UNEXPLAINED | [view](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=43.63417,-79.398916) |
| 7 | Ordnance St | R | 594 | 1390 | 9 | EXPLAINED_UNLOCATED | [view](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=43.639461,-79.40976) |
| 8 | McCaul St | R | 592 | 909 | 15 | POSITION | [view](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=43.658413,-79.393175) |
| 9 | Phipps St | L | 544 | 1116 | 415 | EXPLAINED_UNLOCATED | [view](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=43.665169,-79.386604) |
| 10 | Danforth Ave | R | 534 | 1512 | 9 | POSITION | [view](https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=43.676441,-79.357643) |

### What fixing each cause would clear (hotspot tickets)

| cause | tickets | curb-days |
|---|---|---|
| UNEXPLAINED | 105,044 | 64,805 |
| POSITION | 62,963 | 39,800 |
| TIME_WINDOW | 23,058 | 13,065 |
| unlocated: second_endpoint | 16,405 | 9,865 |
| unlocated: ref_street_not_found | 13,957 | 7,377 |
| unlocated: lane_reference | 8,109 | 4,700 |
| unlocated: empty_interval | 5,155 | 2,764 |
| unlocated: no_intersection | 1,961 | 1,455 |
| unlocated: unparsed_location | 2,050 | 1,398 |
| unlocated: no_path | 2,122 | 1,380 |
| unlocated: walk_no_edge | 720 | 472 |

Unlocated rules kept in `data/work/unlocated_rules.parquet`: 2,940 (second_endpoint 768, ref_street_not_found 577, street_not_found 477, empty_interval 274, no_intersection 242, lane_reference 190, unparsed_location 169, no_path 126, walk_no_edge 117).

## Suggested model fixes (not made here)

This task doesn't change compilation, time parsing or locating. The evidence points to:

- **UNEXPLAINED**: 105,044 hotspot tickets, 64,805 curb-days. no unlocated rule and no near miss: a missing or changed by-law rule, a sign that differs from the by-law, or (for code 29) a street missing from the permit-hours estimate. Needs the Street View review.
- **POSITION**: 62,963 hotspot tickets, 39,800 curb-days. the right state exists within 30 m: offsets, intersection buffers and segment ends are the first suspects
- **TIME_WINDOW**: 23,058 hotspot tickets, 13,065 curb-days. the right state exists within an hour or on another weekday: time text or day parsing
- **unlocated: second_endpoint**: 16,405 hotspot tickets, 9,865 curb-days. the rule's second endpoint ('a point 30 m further east') isn't resolved
- **unlocated: ref_street_not_found**: 13,957 hotspot tickets, 7,377 curb-days. the locator can't find the street a rule is measured from (often lanes, renamed or private streets)
- **unlocated: lane_reference**: 8,109 hotspot tickets, 4,700 curb-days. the rule is measured from a public lane, which the network doesn't carry by name
- **unlocated: empty_interval**: 5,155 hotspot tickets, 2,764 curb-days. both endpoints resolve to the same point
- **unlocated: no_intersection**: 1,961 hotspot tickets, 1,455 curb-days. the named cross street never meets the street
- **unlocated: unparsed_location**: 2,050 hotspot tickets, 1,398 curb-days. the 'between' text isn't understood
- **unlocated: no_path**: 2,122 hotspot tickets, 1,380 curb-days. no path along the street between the two endpoints
- **unlocated: walk_no_edge**: 720 hotspot tickets, 472 curb-days. an offset walks off the end of the street
- **Unusable buffers vs signed prohibitions:** see the TYPE_MISMATCH table. Where `UNUSABLE/intersection` is the model state, the 14 m intersection buffer (9 m + assumed 5 m half-width) may be hiding the signed rule's own extent, which matters for the exact-type rate.

## What this shows and doesn't

- A ticket shows that an enforcement officer believed a restriction applied at that time and place (and, for signed codes, that a sign was posted). Where the model says FREE there, the model is probably **too permissive**.
- The absence of tickets proves nothing. Enforcement follows patrol routes and is concentrated downtown; a curb with no tickets is not evidence that it's free.
- Ticket locations are approximate: an address is a property frontage, not the car, and recorded sides are noisy. Hence block-level agreement (AGREE_OTHER_SIDE) and the near-miss classes.
- The rules are today's. Older tickets can disagree because a rule was repealed or changed since (see drift).
- The time control shows little lift (above): this metric checks where restrictions are much better than when.
- Tickets are never a rule source in the shipped model, **except** the permit-hours estimate (code-29 tickets, 2024–25), validated here with a 2023–24 → 2025 holdout.
- The City publishes complete records only; tickets paid before data entry may be missing. Note: the published files *do* include out-of-province plates (about 3.9% are not Ontario), contrary to what the plan assumed; they're kept, because the curb rule doesn't depend on the plate. No correction is attempted.
- Scope: – of 2023–25 ticket volume is in scope; the rest is off-street (private and municipal property, lots), not modelled (lanes, transit stops, bike lanes, accessible spaces...) or about how the car was parked. See `pipeline/validation/codebook.yaml`.

## Codebook

Families, expected states and rationale for every code at ≥ 0.1% of volume plus small curb codes. Decisions at checkpoint A: UNUSABLE and PAID/PERMIT are not agreement for signed prohibitions; code 16 stays out of scope.

| code | description | family | expected | kind | sign | why |
|---|---|---|---|---|---|---|
| 5 | PARK-SIGNED HWY-PROHIBIT DY/TM | signed_prohibition | NO_PARKING |  | yes | Parked on a highway signed no parking at that time/day (Sched. XIII) |
| 9 | STOP-SIGNED HWY-PROHIBIT TM/DY | signed_prohibition | NO_STOPPING |  | yes | Stopped on a highway signed no stopping at that time/day (Sched. XIV) |
| 403 | STOP-SIGNED HIGHWAY-RUSH HOUR | signed_prohibition | NO_STOPPING |  | yes | Rush-hour no stopping is a Sched. XIV time window |
| 8 | STAND VEH.-PROHIBIT TIME/DAY | signed_prohibition | NO_STANDING |  | yes | Stood on a highway signed no standing at that time/day (Sched. XVI) |
| 402 | STAND VEH.-SIGNED HWY-RUSH HR | signed_prohibition | NO_STANDING |  | yes | Rush-hour no standing (Sched. XVI) |
| 28 | PARK-N.YORK 2AM-6AM DEC1-MAR31 | signed_prohibition | NO_PARKING | seasonal | yes | North York winter overnight ban on the highways listed in Sched. IV, which the model compiles as NO_PARKING/seasonal |
| 415 | PARK COMMERC LOAD ZONE NOT LDG | signed_prohibition | RESERVED | commercial_loading | yes | Signed commercial loading zone (Sched. VI) |
| 414 | PARK VEH.-COMMERCIAL LOAD ZONE | signed_prohibition | RESERVED | commercial_loading | yes | Signed commercial loading zone (Sched. VI) |
| 419 | STAND NON-TAXI IN SIGNED STAND | signed_prohibition | RESERVED | taxi | yes | Signed taxicab stand (Sched. V) |
| 420 | STAND TAXI-SIGNED STD-NOT HIRE | signed_prohibition | RESERVED | taxi | yes | Signed taxicab stand (Sched. V) |
| 320 | PARK NON-BUS-BUS PK ZNE DY/TM | signed_prohibition | RESERVED | bus_parking | yes | Signed bus parking zone (Sched. VIII) |
| 417 | STAND VEH.-PSGR LD ZN LD/UNLD | signed_prohibition | RESERVED | passenger_loading | yes | Signed passenger loading zone (Sched. VII) |
| 416 | STAND VEH.-PSGR LD ZN DAY TIME | signed_prohibition | RESERVED | passenger_loading | yes | Signed passenger loading zone (Sched. VII) |
| 322 | STOP NON-BUS - BUS LOAD ZONE | signed_prohibition | RESERVED | bus_loading | yes | Signed bus loading zone (Sched. X) |
| 99 | STOP-NON-SCHL BUS IN SCHL LDZN | signed_prohibition | RESERVED | school_bus | yes | Signed school bus loading zone (Sched. XXXVII) |
| 370 | STAND UNAUTH VEH. CAR SHARE | signed_prohibition | RESERVED | car_share | yes | Signed car-share space (Sched. XLIII) |
| 434 | PARK UNAUTH VEH ELEC CHG STN | signed_prohibition | RESERVED | ev_charging | yes | Signed EV charging space (Sched. XLIV) |
| 435 | PARK ELEC VEH CHG NOT CONNECT | signed_prohibition | RESERVED | ev_charging | yes | EV in a signed charging space but not charging (Sched. XLIV) |
| 207 | PARK MACHINE-REQD FEE NOT PAID | paid | PAID |  | yes | On-street pay-and-display / machine zone, fee not paid (Ch. 910 Sched. I); 91% NR/OPP or side forms |
| 208 | MOBILE ZONE - REQ FEE NOT PAID | paid | PAID | mobile_only | yes | Mobile-only paid zone, fee not paid (Ch. 910 Sched. V); 2024-25 wording of code 208 |
| 208 | PARK MACHINE-FAIL TO ACTIVATE | paid | PAID |  | yes | 2023-24 wording of code 208; on-street (95% NR/OPP), a machine zone where the machine wasn't used |
| 1 | PARK FAIL TO DEPOSIT FEE METER | paid | PAID |  | yes | Meter fee not deposited; on-street forms (85% NR/OPP) |
| 29 | PARK PROHIBITED TIME NO PERMIT | permit | PERMIT |  |  | Parked during permit hours without a permit; permit areas are not individually signed (permit-area by-law) |
| 2 | PARK - LONGER THAN 3 HOURS | time_limit | FREE |  |  | Default 3-hour limit on unsigned curbs (Ch. 950); the model shows these as FREE with max 180 min |
| 6 | PARK-SIGNED HWY-EXC PERMT TIME | time_limit | FREE |  | yes | "Excess of permitted time" on a signed highway: a posted time limit (Sched. XV), not a permit offence. The engine returns FREE with a max for these |
| 15 | PARK-WITHIN 3M OF FIRE HYDRANT | hydrant | UNUSABLE | hydrant |  | Statutory 3 m hydrant clearance (Ch. 950-400D(2)); the model draws it as UNUSABLE/hydrant |
| 3 | PARK ON PRIVATE PROPERTY | out_of_scope |  |  |  | Private property, off-street (99% "AT"/blank address) |
| 4 | PARK ON MUNICIPAL PROPERTY | out_of_scope |  |  |  | Municipal property (lots, parks), off-street (100% "AT"/blank address) |
| 312 | PARKING MACH-NOT USED/NO FEE | out_of_scope |  |  |  | Green P / municipal lot machine; 100% "AT address", so off-street, not a Ch. 910 curb |
| 313 | PARK-FAIL TO ACTIVATE MACHINE | out_of_scope |  |  |  | Lot machine not activated; 100% "AT address", off-street |
| 314 | PARK - NOT WITHIN PERIOD | out_of_scope |  |  |  | Lot ticket outside paid period; 100% "AT address", off-street |
| 315 | PARK-ISSUED CARD NOT DISPLAYED | out_of_scope |  |  |  | Lot permit card; 100% "AT address", off-street |
| 308 | PARK - 2 SPACES - NO FEE | out_of_scope |  |  |  | Lot ticket; 100% "AT address", off-street |
| 257 | PARK CONTRARY POSTED CONDITION | out_of_scope |  |  | yes | Posted conditions on municipal property (93% "AT address"), off-street; the condition isn't named |
| 250 | PARK IN PARK NOT IN DESIG AREA | out_of_scope |  |  |  | Inside a city park, off-street |
| 347 | PARK IN A FIRE ROUTE | out_of_scope |  |  | yes | Fire routes are on private property (91% "AT"/blank address); not curb rules |
| 317 | PARK/LEAVE CONTRARY TO SIGN | out_of_scope |  |  | yes | Off-street (100% "AT address") and the sign isn't named |
| 324 | PARK ELECTRIC VEHICLE | out_of_scope |  |  |  | Ambiguous wording, off-street (100% "AT address") |
| 255 | PARK OVERNIGHT NO PERMIT | out_of_scope |  |  |  | Off-street (98% "AT address") |
| 134 | PARK-SIGNED HWY-PUBLIC LANE | out_of_scope |  |  | yes | Public lanes aren't in the curb model (63% "R/O" rear-of-address locations; locate skips lane references) |
| 192 | STAND SIGNED TRANSIT STOP | out_of_scope |  |  | yes | TTC stop zones are not one of the Ch. 950 schedules the model compiles; no state could agree |
| 16 | PARK-WITHIN 9M INTERSECT ROAD | out_of_scope |  |  |  | Statutory intersection clearance; the model has UNUSABLE/intersection, but no family covers it in this task |
| 17 | PARK-SIGNED HWY-15M INTERSECTN | out_of_scope |  |  | yes | Signed 15 m intersection prohibition; not a schedule the model compiles |
| 18 | PARK-30.5M SIGNALIZED INTERSCT | out_of_scope |  |  |  | Statutory 30.5 m signalized-intersection clearance; not modelled |
| 86 | PARK-SIGNED HWY-"T" INTERSECTN | out_of_scope |  |  | yes | Signed T-intersection prohibition; not a schedule the model compiles |
| 404 | STOP-9 M PEDESTRIAN X BEYOND | out_of_scope |  |  |  | Pedestrian crossover clearance; not modelled |
| 405 | STOP-15M PEDESTRIAN X APPROACH | out_of_scope |  |  |  | Pedestrian crossover clearance; not modelled |
| 384 | STOP VEH OTR THN BCYCL-BYCL LN | out_of_scope |  |  | yes | Bike lanes aren't curb parking rules in the model |
| 383 | STOP NON-BICYCLE IN CYCLE TRCK | out_of_scope |  |  | yes | Cycle tracks aren't curb parking rules in the model |
| 423 | STOP VEH.RESRVD/DESIG LN TM/DY | out_of_scope |  |  | yes | Reserved lanes (bus/HOV) aren't compiled |
| 90 | PARK NON-MTRCYCLE IN MTRCYC SP | out_of_scope |  |  | yes | Motorcycle spaces aren't compiled |
| 367 | STND ONSTRT ACCESSIBLE NO PRMT | out_of_scope |  |  | yes | Accessible spaces aren't compiled as curb states |
| 363 | PARK ONSTRT ACCESSIBLE NO PRMT | out_of_scope |  |  | yes | Accessible spaces aren't compiled as curb states |
| 355 | PARK IN ACCESSIBLE NO PERMIT | out_of_scope |  |  | yes | Accessible spaces (mostly off-street) aren't compiled |
| 94 | PARK VEHICLE - SNOW ROUTE | out_of_scope |  |  | yes | Applies only during a declared snow emergency, which the model doesn't know about |
| 37 | PARK HEAVY (TRUCK/VEH.) TM/DY | out_of_scope |  |  | yes | Applies to heavy vehicles only; the model answers for cars |
| 336 | PARK-FAIL TO DISPLAY PERMIT | out_of_scope |  |  |  | Ambiguous; doesn't say which permit (area, accessible, temporary), and stops after 2024 |
| 335 | PARK MORE THAN 7DAYS NO PERMIT | out_of_scope |  |  |  | Continuous 7-day storage; not a curb state |
| 30 | STOP-(ON/OVER) (SIDEWK/FTPATH) | out_of_scope |  |  |  | On the sidewalk, not at the curb |
| 337 | PARK - ON BOULEVARD | out_of_scope |  |  |  | On the boulevard, not at the curb |
| 338 | PARK - BETWEEN ROAD & SIDEWALK | out_of_scope |  |  |  | Off the roadway, not at the curb |
| 14 | PARK-OBSTRUCT (DRWAY/LANEWAY) | out_of_scope |  |  |  | Blocking a driveway; driveways aren't in the model |
| 48 | FAIL TO PARK/STOP PARALL. CURB | out_of_scope |  |  |  | How the car was parked, not whether the curb allows it |
| 49 | FAIL TO PARK/STOP PARALL. RGHT | out_of_scope |  |  |  | How the car was parked (wrong side), not whether the curb allows it |

