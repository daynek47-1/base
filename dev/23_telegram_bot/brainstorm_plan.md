# Brainstorm: Telegram Bot Integration

## Objective
Push critical notifications to the user's phone.

## Logic
- **Setup:** User provides `bot_token` and `chat_id` in `config.ini`.
- **Triggers:**
  - "Whale" Bonus found (PV > 90).
  - Scraper crash (Fatal error).
  - Daily summary report.
- **Action:** Send a formatted message via HTTP POST to Telegram API.

## Tech Stack
- `requests`.
