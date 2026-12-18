---
name: offline-first-local-sync
description: "Builds offline-first data in a client app: a local database mirror per device, optimistic local writes, background sync, a conflict policy written down as a decision, and an owner filter (user, and tenant when there are tenants) in every local query and write. Use when adding a synced collection, a sync service, or a local query."
metadata:
  triggers:
    files:
      - '**/*sync*.dart'
      - '**/*local*.dart'
    keywords:
      - offline
      - optimistic
      - sync
      - conflict
      - userId
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Offline-First Local Sync

## Rules

1. **The local database mirrors each synced collection.** Reads come from the local copy. The server is the source of truth for conflicts.
2. **Writes are optimistic.** Save locally at once and sync in the background. The UI shows the user's own change before the network answers.
3. **Sync runs in the background.** Triggers (polling, push notifications, reconnection) start it; debounce bursts. Sync logic lives in services, not in widgets.
4. **The conflict policy is an explicit, written decision.** The simplest is last-writer-wins. A version per row decided by the server is safer when a lost edit matters: each synced row carries a version or tag, each write sends the tag the client last read (for example `If-Match`), and a stale tag is rejected (for example `412`) and shown to the user, never merged or overwritten silently. Use a merge policy such as CRDT only for a row that several users edit at the same time, and only after an explicit decision.
   Whatever the policy: a failed push keeps its operation (an update is never retried as a create), and a pull never moves the base version of a row with a pending local change.
5. **The local database is per device, not per account.** Every local row has an owner (the user, and the tenant when the app has tenants), stored with no default. Filter every local query and write by the owner. Without the filter, data of one account or organization is visible after switching on the same device. When the key can be NULL (signed-out use), store a fixed guest sentinel instead, so unique keys and the filter still match.
   Queued writes of another owner are held, never sent; a queued write carries its own owner's tenant, so the server can refuse a mismatch.
6. **Show sync state.** Loading, empty, error and offline states must be visible; mark each change that has not synced yet.

## Checklist for a new synced collection

- [ ] Local table with the owner columns (user, and tenant when the app has tenants).
- [ ] Every repository query and write filters by them.
- [ ] Optimistic write, with rollback when the server rejects it.
- [ ] Conflict policy written down; with a version per row, writes send the last-read tag and a rejection reaches the user.
- [ ] Test: data of one account or organization is not visible after switching to another on the same device.

## Example: owner filter in a local repository (Drift)

```dart
Expression<bool> _ownerFilter(GeneratedColumn<String> col) {
  return col.equals(_userId ?? kGuestOwner); // kGuestOwner: a fixed non-null value, e.g. '_guest'
}
```

Every read and write in the repository applies the filter. The guest sentinel exists because `NULL` never matches another `NULL` in a composite key. The repository's shared filter helper, tables and sync services are in SPECIFICS.

## Related Topics

- Retry and timeouts: `resilience-patterns`.
- Data consistency review: `data-consistency-review`.
