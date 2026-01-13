# Brainstorm: Session Persistence v2 (Encrypted Storage)

## Objective
Secure the session cookies stored in the database.

## Logic
- **Key Management:** Generate a local `secret.key` on first run (if not exists).
- **Encryption:**
  - Before DB Insert: Encrypt the pickled cookie object using `Fernet` (AES).
  - After DB Select: Decrypt before use.
- **Benefit:** If `base.db` is leaked, session tokens are useless without the key.

## Tech Stack
- `cryptography` library (`Fernet`).
