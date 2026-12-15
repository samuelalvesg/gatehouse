# JWT and Token Verification

Adapted from Claude-BugHunter (CC BY 4.0), see PROVENANCE.md.

Checklist companion; use with ATTACK-CLASSES.md.

Review criteria for signed tokens (JWT, JWS, and similar bearer tokens). Use when
code issues, verifies or stores tokens. The question for each check is whether the
verifier accepts only tokens it would have issued, for the caller it names, while
they are valid. Each check states what good looks like.

## 1. Algorithm allowlist

- **Check JWT-1.1:** the verifier is configured with an explicit list of accepted algorithms
  for each key, and the token's `alg` header is only checked against that list.
  **Good looks like:** `alg` is not read to choose the verification method. One
  library call pins one algorithm (for example `RS256` only).

- **Check JWT-1.2:** tokens with `alg: none` (or any unsigned form) are always rejected as
  bearer credentials.

- **Check JWT-1.3:** no code path accepts `HS*` and `RS*`/`ES*` with the same key material.

## 2. Key and algorithm confusion

- **Check JWT-2.1:** an asymmetric verification key (public key, JWKS entry) is never used
  as a symmetric HMAC secret. Symmetric and asymmetric keys are stored and loaded
  through separate code paths.
  **Good looks like:** key type is derived from configuration, not from the token.

- **Check JWT-2.2:** `kid`, `jku`, `x5u` and `jwk` header parameters are not trusted to
  select or load a key.
  **Good looks like:** `kid` selects among keys already loaded from a trusted
  source; `jku`/`x5u` URLs are not fetched from tokens; embedded `jwk` keys are
  rejected.

- **Check JWT-2.3:** when `kid` is used to look up a key, the value is matched against a
  fixed set of identifiers, not used in a file path, SQL query or shell command.

## 3. Required claims

- **Check JWT-3.1:** `exp` is required and enforced, with a bounded clock-skew tolerance
  (commonly no more than a few minutes).

- **Check JWT-3.2:** `nbf` and `iat` are validated when present.

- **Check JWT-3.3:** `iss` is compared to the exact expected issuer string.

- **Check JWT-3.4:** `aud` is compared to the exact expected audience for this service.
  A token issued for another service is rejected even when signed correctly.

- **Check JWT-3.5:** `sub`, `role`, tenant and scope claims are used for authorization only
  after the signature and the claims above pass. Authorization still checks the
  resource on the server (see the access-control checks in `ATTACK-CLASSES.md`).

## 4. Lifetime and revocation

- **Check JWT-4.1:** access tokens are short-lived. Long-lived tokens have a documented
  reason and a revocation path.

- **Check JWT-4.2:** refresh tokens are rotated on use, and reuse of an old refresh token
  revokes the family or session.

- **Check JWT-4.3:** logout and password change invalidate sessions that hold the token,
  or the token lifetime is short enough that this is documented.

## 5. Key management and rotation

- **Check JWT-5.1:** signing keys come from a secret store or a managed key service, not
  from source code, a default value, or a build artifact.

- **Check JWT-5.2:** the key length and type meet the algorithm (HMAC secrets random and at least as long as the hash output, 256 bits for HS256, RFC 7518 section 3.2; RSA of at least 2048 bits; EC on an approved curve).

- **Check JWT-5.3:** rotation is possible without a deploy: the verifier accepts the new key
  and retires the old one on a schedule, and the `kid` is set on issued tokens.

- **Check JWT-5.4:** keys are not logged or returned in errors. A JWKS endpoint publishes
  only public parameters (no `d`, `p`, `q`) and never symmetric keys.

## 6. Storage on the client

- **Check JWT-6.1:** tokens are stored where the threat model allows. Web clients prefer
  `HttpOnly`, `Secure`, `SameSite` cookies, with CSRF protection on state-changing
  requests, over script-readable storage; mobile
  clients use the platform keystore or secure storage.
  **Good looks like:** no token written to logs, URLs, analytics events, crash
  reports or local files in plain text.

- **Check JWT-6.2:** tokens are not placed in query strings, where they reach proxies and
  logs.

## 7. Error handling

- **Check JWT-7.1:** verification failures return the same generic error to the caller.
  Internal reasons (which claim failed, which key was tried) are logged server-side
  only.

## Review output

For each failed check: file path, line, the check id above, the observed behaviour,
and the expected behaviour. Mark a check `NOT VERIFIED` when the issuing system or
the key store is outside the repository.
