---
name: flutter-security
description: "Protects tokens and personal data in a Flutter app: secure storage, public build-time configuration with --dart-define, no secrets in the binary, obfuscated release builds, PII masking in logs, and HTTPS-only networking. Use when storing credentials, handling personal data, configuring builds, or reviewing a release."
metadata:
  triggers:
    files:
    - '**/*_local_datasource.dart'
    - '**/*_storage*.dart'
    - 'pubspec.yaml'
    - '**/*_http_client.dart'
    keywords:
    - flutter_secure_storage
    - SharedPreferences
    - dart-define
    - obfuscate
    - PII
    - token
---

> Before acting, read `.claude/skills/flutter-security/SPECIFICS.md` if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.
# Mobile Security

## **Priority: P0 (CRITICAL)**

## Implementation Workflow

1. **Tokens and personal data** go in `flutter_secure_storage`. Never in `shared_preferences`, plain files or logs.
2. **The app holds no secret.** Anything shipped in the binary can be extracted, including values passed with `--dart-define` and obfuscated code. Use `--dart-define` only for public configuration (for example, the API base URL). Keep service credentials and private API keys on the backend, which calls the third party for the app. Keep signing keys out of the repository.
3. **Release builds** use `--obfuscate --split-debug-info=<folder>` and keep the symbol files out of the repository. Obfuscation is a deterrent, not a control: keep sensitive rules on the backend.
4. **Mask PII in logs.** Log identifiers, not e-mails, phones, documents or tokens. Check analytics events the same way.
5. **HTTPS only.** Every base URL uses `https`. Certificate validation is never disabled outside debug builds, and a debug-only bypass is marked in code and in the docs.

Decisions that are not part of this skill and must be made per product: certificate pinning, and root or jailbreak detection. Record the decision in the project before adding either one.

## Reference & Examples

See [references/implementation.md](references/implementation.md) for secure storage and the release build command, and [references/network-security.md](references/network-security.md) for HTTPS and certificate rules.

## Anti-Patterns

- **No secrets in `shared_preferences`**: use secure storage.
- **No keys or URLs with credentials in the app**, by `--dart-define` or otherwise: move the call to the backend.
- **No unobfuscated release builds**.
- **No PII in logs or analytics**.
- **No certificate validation switched off in release builds**.

## Related Topics

- Token refresh and the auth interceptor: `flutter-retrofit-networking`.
- Backend and OWASP review: `owasp-sanitizer`.
