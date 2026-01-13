# Brainstorm: PV Algorithm v2 (User Weights)

## Objective
Allow users to customize the "Perceived Value" formula without editing python code.

## Logic
- **Config:** Add `[PV_WEIGHTS]` section to `config.ini`.
  - `amount_weight = 1.0`
  - `rollover_penalty = 1.25`
  - `max_cashout_log_base = 3776`
- **Implementation:** Update `filter.calc()` to read these values from `c.C` (Config object) instead of using hardcoded magic numbers.

## Tech Stack
- `configparser`.
