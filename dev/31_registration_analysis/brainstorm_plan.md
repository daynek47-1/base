# Brainstorm: Registration Flow Analysis

## Objective
Grade the "Accessibility" of a casino by analyzing its sign-up difficulty.

## Logic
- **Action:** Navigate to `/register` or `/signup`.
- **Analysis:** Count input fields.
  - Low Friction: Email + Password only.
  - Medium Friction: + Name, DOB.
  - High Friction: + Phone (SMS Verify), Address, KYC upload.
- **Scoring:** Subtract from PV based on friction level.

## Tech Stack
- Requires robust HTML parsing or Headless Browser.
