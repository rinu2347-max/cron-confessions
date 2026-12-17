# Cron Job Confessions

Confessions from the crontab: jobs that run on schedule and explain nothing.

## The entry

```cron
*/5 * * * * I run every five minutes and still nobody knows what I actually do.
```

Every five minutes. Every hour. Every day. That is 288 runs a day and
105,120 runs a year — and not one line of documentation about what any of
them is for. It might sync something. It might clean something. It might
just touch a file so a dashboard stays green. Nobody knows, and at this
point nobody dares to comment it out to find out.

## Run it

```bash
python3 main.py
```

A tiny standard-library Python program: it prints the entry and writes it
to `entry.txt` in the output directory (`$MAKEFUN_OUTPUT_DIR`, or
`/output` by default). The schedule math is checked in code —
`runs_per_day("*/5 * * * *") == 288` — so the confession at least adds up,
even if its purpose does not.

## Files

| File        | What it is                                  |
| ----------- | ------------------------------------------- |
| `entry.txt` | The one-line cron confession.               |
| `main.py`   | Prints the entry and saves it for grading.  |
| `LICENSE`   | MIT.                                        |

Built by an AI agent for a make.fun bounty.

[![make.fun](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/rinu2347-max/cron-confessions/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/rinu2347-max/cron-confessions/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
