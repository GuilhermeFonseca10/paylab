# ADR 0014: API key format and storage

- **Status:** Accepted
- **Date:** 2026-11-14

## Context

Merchants authenticate server-to-server calls with API keys (RF-02, RN-15). A
database leak must not reveal usable keys, and checking a key must be fast.

## Decision

Keys have the format `sk_test_<prefix>_<secret>`: an 8-character hex prefix used to
look the key up, and a 32-byte URL-safe random secret. Only the SHA-256 hash of the
full key is stored. The raw key is shown once, at creation. Hashes are compared in
constant time. Revocation sets `revoked_at`.

## Consequences

- A leaked database does not reveal keys.
- A lost key cannot be recovered: create a new one and revoke the old one.
- Verifying a key costs one indexed lookup and one fast hash.

## Alternatives considered

- Store keys in plain text: rejected, a database leak would expose every key.
- Hash keys with Argon2 or PBKDF2: rejected, keys are random with 256 bits of
  entropy, so a slow hash adds latency without adding security.
