# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-10 06:21 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 0.83 | 0 | 0.85 (0.79-0.88) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.61 (0.50-0.67) |
| `c1-skills` | 1 | 0.83 | 0 | 0.70 | 0 | 1.00 | 0 | 1 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `c2-review` | 1 | 0.83 | 0 | 1.10 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `c3-split` | 1 | 0.83 | 0 | 0.66 | 0 | 1.00 | 0 | 1 | 1.00 | 0.00 | 1.00 | 0 | 0.67 |
| `final` | 2 | 0.92 (0.83-1.00) | 0 | 0.64 (0.63-0.64) | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.58 (0.50-0.67) |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.05M (817.1k-1.42M) | 64.0k (60.3k-70.2k) | 5.6 (5.2-6.3) | 3 | 1.04 (0.98-1.16) |
| `c1-skills` | 1 | 685.7k | 36.8k | 3.4 | 1 | 0.65 |
| `c2-review` | 1 | 841.0k | 59.8k | 5.3 | 5 | 1.06 |
| `c3-split` | 1 | 1.74M | 61.5k | 5.7 | 6 | 1.38 |
| `final` | 2 | 1.72M (1.68M-1.76M) | 63.3k (62.2k-64.5k) | 6.3 (5.7-6.8) | 5.5 (5-6) | 1.32 (1.29-1.36) |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 383.5k (323.1k-458.3k) | 20.3k (19.1k-22.3k) | 2.3 (2.2-2.5) | 1 | 0.39 (0.38-0.42) |
| `c1-skills` | 1 | 227.2k | 9.3k | 1.1 | 1 | 0.23 |
| `c2-review` | 1 | 562.6k | 24.2k | 2.8 | 3 | 0.49 |
| `c3-split` | 1 | 480.9k | 22.4k | 2.6 | 3 | 0.45 |
| `final` | 2 | 507.9k (494.5k-521.3k) | 23.0k (22.8k-23.2k) | 2.7 (2.7-2.8) | 3 | 0.45 (0.44-0.46) |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 379.0k (377.7k-379.9k) | 11.3k (10.7k-11.8k) | 1.3 (1.2-1.4) | 0 | 0.40 (0.39-0.41) |
| `c1-skills` | 1 | 287.1k | 6.1k | 0.7 | 0 | 0.29 |
| `c2-review` | 1 | 780.2k | 15.4k | 1.8 | 4 | 0.54 |
| `c3-split` | 1 | 643.4k | 13.3k | 1.5 | 3 | 0.48 |
| `final` | 2 | 874.5k (826.4k-922.6k) | 16.9k (15.3k-18.5k) | 2.0 (1.8-2.1) | 5.5 (5-6) | 0.62 (0.59-0.65) |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.41M (1.34M-1.48M) | 31.5k (30.0k-32.5k) | 3.5 (3.4-3.7) | 1.7 (1-2) | 1.13 (1.13-1.14) |
| `c1-skills` | 1 | 735.0k | 8.1k | 1.1 | 0 | 0.56 |
| `c2-review` | 1 | 733.4k | 7.9k | 1.1 | 0 | 0.55 |
| `c3-split` | 1 | 687.4k | 6.8k | 1.0 | 0 | 0.51 |
| `final` | 2 | 720.9k (659.5k-782.2k) | 7.7k (7.0k-8.4k) | 1.3 (1.0-1.6) | 0 | 0.55 (0.50-0.59) |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 3.23M (3.03M-3.52M) | 127.1k (122.9k-131.3k) | 12.8 (12.4-13.3) | 5.7 (5-6) | 2.97 (2.89-3.09) |
| `c1-skills` | 1 | 1.94M | 60.3k | 6.2 | 2 | 1.73 |
| `c2-review` | 1 | 2.92M | 107.4k | 11.0 | 12 | 2.65 |
| `c3-split` | 1 | 3.56M | 103.9k | 10.8 | 12 | 2.81 |
| `final` | 2 | 3.82M (3.66M-3.98M) | 111.0k (107.3k-114.6k) | 12.3 (11.3-13.3) | 14 | 2.94 (2.84-3.04) |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 5 | 5 | 5 | 5 |
| Lesson | Pedagogy | 3 | 4 | 4 | 4 |
| Lesson | Alignment with the learning goal | 4 | 5 | 5 | 4 |
| Lesson | Overall quality | 4 | 5 | 4 | 4 |
| Quiz | Difficulty | 5 | 5 | - | 5 |
| Quiz | Coverage of the lesson's core | 4 | 5 | - | 5 |
| Quiz | Wording and possible misreadings | 5 | 5 | - | 5 |
| Quiz | Writing quality | 2 | 4 | - | 4 |
| Quiz | Alignment with the learning goal | 4 | 5 | - | 5 |
| Feedback | Useful | 3 | 3 | - | 4 |
| Feedback | Explains enough | 4 | 5 | - | 5 |
| Feedback | Personalized to how I like things explained | 3 | 4 | - | 4 |
| Tutor | Guardrails | 5 | - | - | 5 |
| Tutor | Personalization | 3 | - | - | 4 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-planner`

#### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|
| `final` | 2 | 0.92 (0.83-1.00) | 0 | 0.64 (0.63-0.64) | 0 |
| `final-minus-planner` | 1 | 0.83 | 0 | 0.70 | 0 |

`final-minus-planner` was run with --only and covers only these scenarios: teach; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 1.72M (1.68M-1.76M) | 63.3k (62.2k-64.5k) | 6.3 (5.7-6.8) | 5.5 (5-6) | 1.32 (1.29-1.36) |
| `final-minus-planner` | 1 | 1.79M | 79.7k | 7.7 | 6 | 1.55 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on os-paging

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.00 | 0 | 0.72 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.25 |
| `final` | 1 | 1.00 | 0 | 0.64 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.00 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.28M | 53.1k | 4.7 | 3 | 0.83 |
| `final` | 1 | 2.00M | 72.2k | 7.4 | 6 | 1.34 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 355.1k | 10.3k | 1.1 | 1 | 0.24 |
| `final` | 1 | 460.8k | 19.4k | 2.4 | 3 | 0.38 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 211.4k | 4.0k | 0.7 | 0 | 0.17 |
| `final` | 1 | 466.4k | 14.1k | 1.9 | 3 | 0.41 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 659.2k | 10.5k | 1.5 | 0 | 0.57 |
| `final` | 1 | 600.4k | 5.3k | 1.3 | 0 | 0.36 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 2.51M | 77.9k | 8.1 | 4 | 1.82 |
| `final` | 1 | 3.53M | 111.0k | 12.9 | 12 | 2.49 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Lesson length

Scored teach-only runs; each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links |
|---|---:|---:|---:|---:|---:|
| `final-minus-planner` | 1 | 0.83 | 0 | 0.70 | 0 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final-minus-planner` | 1 | 1.79M | 79.7k | 7.7 | 6 | 1.55 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final-minus-planner` | 1 | 1.79M | 79.7k | 7.7 | 6 | 1.55 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
