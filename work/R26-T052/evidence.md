# R26-T052 check evidence

## Command and environment

- Command: `/private/tmp/task1-venv/bin/python work/R26-T052/check.py`
- Python: 3.11.17
- pytest: 9.2.0
- Result: 7 passed, 0 failed

## Cases and expected results

| Input case | Expected result | Observed result |
|---|---|---|
| Difficulty `1`, secret `50`, guess `50` | Easy difficulty permits 15 attempts; the correct guess wins on attempt 1. | Printed 15 attempts and `Attempts: 1/15`. |
| Difficulty `2`, secret `50`, guess `50` | Medium difficulty permits 10 attempts; the correct guess wins on attempt 1. | Printed 10 attempts and `Attempts: 1/10`. |
| Difficulty `3`, secret `50`, guess `50` | Hard difficulty permits 5 attempts; the correct guess wins on attempt 1. | Printed 5 attempts and `Attempts: 1/5`. |
| Difficulty `1`, secret `1`, guess `1` | The inclusive lower bound is accepted and wins on attempt 1. | Printed `Attempts: 1/15` and guess history `1`. |
| Difficulty `2`, secret `50`, guess `50` | An ordinary in-range guess is accepted and wins on attempt 1. | Printed `Attempts: 1/10` and guess history `50`. |
| Difficulty `3`, secret `100`, guess `100` | The inclusive upper bound is accepted and wins on attempt 1. | Printed `Attempts: 1/5` and guess history `100`. |
| Difficulty `1`, secret `100`, guesses `0`, `101`, `100` | `0` and `101` are rejected without spending attempts or entering history; `100` then wins on attempt 1. | Printed the range warning twice, all three prompts showed 15 remaining, and history contained only `100`. |

## Source contract anchors

- `MIN_NUMBER` and `MAX_NUMBER`: `games/Number-Guessing-Game/Number-Guessing-Game.py:17-18`.
- Difficulty-to-attempt mapping: `games/Number-Guessing-Game/Number-Guessing-Game.py:21-25`.
- Inclusive guess check: `games/Number-Guessing-Game/Number-Guessing-Game.py:76-78`.
- Attempt increment and history append after validation: `games/Number-Guessing-Game/Number-Guessing-Game.py:80-81`.
