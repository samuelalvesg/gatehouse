---
name: dotnet-flutter-hotspots
description: "Review checklist of frequent defects in C#/.NET services and Flutter/Dart apps: async misuse, EF Core pitfalls, DI lifetimes, cancellation, disposal, state management, rebuild/stream leaks, offline/sync. Use when reviewing or writing C# backend code or Flutter code."
---

> Before acting, read `.claude/skills/dotnet-flutter-hotspots/SPECIFICS.md` if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.
# C# / .NET
- **Async**: async all the way; no `.Result`/`.Wait()`; `CancellationToken` as last parameter and passed down; `ConfigureAwait(false)` in libraries; no `async void` except event handlers; don't fire-and-forget without error handling (use hosted services/queues).
- **Disposal/lifetimes**: `IHttpClientFactory` (no `new HttpClient()` per call); scoped services not captured by singletons; `IAsyncDisposable`; `using` for streams/connections.
- **EF Core**: `AsNoTracking` for reads; project to DTOs; avoid N+1 (`Include`/batch); no `ToList()` before filtering; keyset pagination; explicit transactions for multi-step writes; migrations reviewed, defaults for new non-null columns/collections; concurrency tokens for contended rows; no lazy loading surprises. See `query-performance-tuner`.
- **Layering**: application services free of HTTP types; exceptions as contract; validation at the edge; no static mutable state; DI over `new`.
- **Hot paths**: avoid LINQ/allocations/boxing/string concat; `Span<T>`, `ArrayPool`, `ValueTask`, source-generated JSON/logging; `Channel<T>` pipelines with bounded capacity.
- **Security/resilience**: parameterized queries, authz on every endpoint, secrets from config/env, timeouts + retries via resilience pipelines (`resilience-patterns`).

# Flutter / Dart
- **State**: single owner per piece of state; Riverpod providers scoped and disposed (`autoDispose` where appropriate), no logic in `build()`, no `BuildContext` across async gaps (check `mounted`), immutable models.
- **Streams/timers**: cancel subscriptions/timers/controllers in `dispose`; avoid multiple listeners on single-subscription streams; for high-rate data batch per frame and keep last value per key.
- **Rebuilds**: `const` constructors, narrow selectors (`ref.watch(provider.select(...))`), split widgets, builders with keys for lists, `RepaintBoundary` for heavy paint; profile in profile mode (`performance-profiling`).
- **Lists and images**: `ListView.builder` for long lists (a plain `ListView(children: ...)` builds every item); paginate network lists (about 20 items per page); set `memCacheWidth`/`maxWidth` when loading images; parse large JSON with `compute()`; check repaints with `debugRepaintRainbowEnabled`.
- **Async/UI**: show loading/empty/error/offline states; run CPU-heavy work off the UI isolate (`Isolate.run`, `compute()` or asynchronous Rust FFI), because `await` alone does not move work off it; handle every `Future` error.
- **Offline/sync**: local DB as source of truth (Drift), queue writes with idempotency keys, conflict policy written down, visible sync state; request errors → fallback, never crash.
- **Platform/FFI**: generated bindings regenerated not edited; web vs native conditional imports; permissions and lifecycle handled.
- **Tests**: widget tests for the 5 states, provider tests with overrides, golden tests only for stable UI, integration test that the app starts (cold start + native core responds).

## Workflow

1. Scope the review to the changed files (`git diff --stat`).
2. Run the checklist for the language of each file (C# or Dart).
3. For each finding, record file and line, the failure scenario, and the fix.
4. Confirm a finding with a test or a reproducible step before reporting it as a defect; otherwise report it as a suspicion.
5. Re-check the changed lines after the fix.

# Output (≤15 lines)
`FILE:LINE | area | issue | failure scenario | fix`.

## Related skills
- `performance-profiling`: measure before changing a hot path.
- `query-performance-tuner`: EF Core and query defects.
- `resilience-patterns`: timeouts, retries and breakers.
