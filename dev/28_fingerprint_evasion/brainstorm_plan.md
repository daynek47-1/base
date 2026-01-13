# Brainstorm: Fingerprint Evasion (Canvas/Audio)

## Objective
Defeat advanced browser fingerprinting scripts.

## Logic
- **Problem:** `cloudscraper` is good, but static headers are detectable.
- **Solution (Headless):** If we move to a headless browser (Playwright), inject JS to:
  - Add random noise to Canvas rendering.
  - Add random noise to AudioContext oscillator.
  - Spoof WebGL vendor/renderer strings.
- **Solution (Requests):** Improve header consistency (Cipher suites order).

## Tech Stack
- `Playwright` (future) or `tls-client` library (Python wrapper for Go's TLS client).
