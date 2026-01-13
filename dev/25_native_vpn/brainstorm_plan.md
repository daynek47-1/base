# Brainstorm: Native VPN/WireGuard Support

## Objective
Rotate IP addresses at the network interface level, bypassing proxy limitations.

## Logic
- **Config:** Directory of WireGuard configs (`.conf`).
- **Rotation:**
  - `wg-quick down wg0`
  - Select random config.
  - `wg-quick up wg0`
- **Benefit:** Full system traffic encryption, appearing as residential ISP traffic (depending on provider).

## Tech Stack
- `subprocess` calling `wg-quick`.
- Root access usually required on Android.
