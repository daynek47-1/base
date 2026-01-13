# Brainstorm: IP Health v2 (Auto-Healing)

## Objective
Transform the IP monitoring system from passive warning to active defense.

## Logic
- **Trigger:** `IP Score > 50` (detected by AbuseIPDB check).
- **Action (Proxy Mode):** 
  - Mark current proxy as "Burned".
  - Call `network.rotate_proxy()`.
  - Re-check health. Repeat until green.
- **Action (Mobile Mode):**
  - Check if running on Termux + Android.
  - Execute `termux-telephony-call` or `adb shell cmd connectivity airplane-mode enable` -> wait 5s -> `disable`.
  - Verify new IP via `ident.me`.

## Tech Stack
- `termux-api` package.
- `adb` (optional for rootless).
