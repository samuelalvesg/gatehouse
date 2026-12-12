# Provenance

- type: derived work (rewritten, no text kept verbatim)
- source: skill `migration-safety` of the `backend-design` plugin 0.2.0 (`sheitabrk/backend-design`)
- license: MIT, copyright sheitabrk and contributors (https://opensource.org/license/mit); attribution kept in `.claude/NOTICE.md`
- commit: NOT VERIFIED (plugin copy read from a local install; upstream commit not recorded)
- last_checked: 2026-12-10 (promoted from a consumer repository copy; plugin not compared again)
- changes: rewritten for EF Core and PostgreSQL; SQL examples replaced by `migrationBuilder` calls; repository-specific script paths, commands, project names and incident names removed from the core (they belong in each repository's `SPECIFICS.md`); added the `AlterColumn` type-change row, the compiled-model gate and the cross-link to `release-safety-review`.
