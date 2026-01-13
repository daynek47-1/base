# Brainstorm: Crypto Wallet Validator

## Objective
Validate deposit addresses for crypto casinos to ensure safety.

## Logic
- **Regex:**
  - BTC: `^[13][a-km-zA-Z1-9]{25,34}$`
  - ETH: `^0x[a-fA-F0-9]{40}$`
- **Validation:** When parsing "Deposit Methods", check if provided example addresses match the regex.
- **Fraud Check:** Check addresses against a known "Scam Wallet" database (API).

## Tech Stack
- `re`.
