# Licenses

> **Available since:** 0.1.0 · **Platforms:** Windows x64

The engine contains infrastructure to verify signed license files offline. **No license terms, prices or editions are offered at this time**, and no production issuer key exists, so `zovex hub license` cannot accept any license yet and says so.

What the verifier checks:

- the issuer's ECDSA P-256 signature (Windows CNG);
- the time: it was not issued more than a day ahead of the clock, and `expires` has not passed;
- an optional machine binding (a SHA-256 fingerprint of CPU name, logical CPU count and RAM size).

Possible results: `valid`, `expired`, `not_yet_valid`, `wrong_machine`, `untrusted`, `malformed`.

A license names an edition and a scope (`engine_use` or `game_distribution`) as plain labels. The engine attaches no terms to them. Commercial terms, if any, will be published by ZOVEX Studios separately.
