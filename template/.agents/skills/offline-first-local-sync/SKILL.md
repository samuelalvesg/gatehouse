---
name: offline-first-local-sync
description: "Builds offline-first data in a client app: a local database mirror per device, optimistic local writes, background sync, a default last-writer-wins conflict policy, and a user filter in every local query. Use when adding a synced collection, a sync service, or a local query."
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
4. **Conflict policy defaults to last-writer-wins.** Use a merge policy such as CRDT only for a row that several users edit at the same time, and only after an explicit decision.
5. **The local database is per device, not per account.** Filter every local query by the current user or tenant. Without the filter, data of one account is visible after switching accounts on the same device. When the key can be NULL (signed-out use), store a fixed guest sentinel instead, so unique keys and the filter still match.
6. **Show sync state.** Loading, empty, error and offline states must be visible; mark each change that has not synced yet.

## Checklist for a new synced collection

- [ ] Local table with a user or tenant column.
- [ ] Every repository query filters by that column.
- [ ] Optimistic write, with rollback when the server rejects it.
- [ ] Conflict policy written down.
- [ ] Test: data of one account is not visible after switching to another on the same device.
