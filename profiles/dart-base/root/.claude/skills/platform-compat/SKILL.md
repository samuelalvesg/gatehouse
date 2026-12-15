---
name: platform-compat
description: "Keeps a multi-platform Flutter/Dart app compiling and behaving on every target (web, Android, iOS, Linux, Windows, macOS): a capability matrix per feature, conditional imports with a tested stub for each unsupported platform, no platform-only import reachable from the shared entrypoint, and a per-platform compile check. Use when a spec, design, change or review touches a plugin, dart:io, dart:ffi, a web API, native/FFI code, the entrypoint or bootstrap, or any feature that differs by platform (tray, picture-in-picture, notifications, file access, auth providers)."
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Platform compatibility

A run-time check (`kIsWeb`, `Platform.isX`) never removes an import from compilation. One platform-only import reachable from the entrypoint breaks the build of every other platform. This skill is the single procedure; agent files and other skills only point here.

## Terms

- **Target**: web, Android, iOS, Linux, Windows, macOS.
- **Platform-only import**: `dart:ffi`; `dart:html`, `dart:js_interop`, `package:web`; a plugin without an implementation for a target, or one that uses `dart:ffi` transitively; `dart:io` in new code (it compiles on the web, but every call throws).
- **Selector**: the file with the conditional import or export. **Branch**: a file it selects. **Stub**: the default branch, used where the feature is unsupported.

## 1. Spec (requirements)

Add a `Platforms` table to the spec of every client-facing change:

| Target | Support | What the user sees |
|---|---|---|
| web | supported / degraded / unsupported | normal / reduced behaviour / control hidden or "not available on this platform" |

- One row per target. A feature that is identical everywhere says so in one line instead.
- `unsupported` never means a crash or a control that does nothing: the user sees the control hidden or an explanation.
- Each `degraded` or `unsupported` row gets at least one scenario (a `Scenario Outline` with a `platform` column works).

## 2. Design (architecture)

1. Confirm the matrix. For every plugin or library, record its declared platforms and whether it uses `dart:ffi` (its `pubspec.yaml` `flutter.plugin.platforms` and its dependency tree).
2. Where one library does not cover every target, choose a pair behind one interface (for example a native client and a web client).
3. Put the selector in the lowest package that owns the interface. A native plugin dependency goes only into a package the web build does not compile, or every import of it goes through a selector.
4. Pass the matrix and the selector location to the implementer in the handoff field `PLATFORMS`.

## 3. Implementation

1. Interface in a neutral file (no platform import). It exposes `bool get isSupported` or a typed "unsupported" result.
2. Selector, stub first:

   ```dart
   export 'feature_stub.dart'
       if (dart.library.io) 'feature_io.dart'
       if (dart.library.js_interop) 'feature_web.dart';
   ```

   Use `dart.library.js_interop` for the web (true under JS and Wasm), not the legacy `dart.library.html`. Use `dart.library.ffi` when the branch needs FFI.
3. OS differences inside the native branch: a run-time `switch (defaultTargetPlatform)` with a no-op fallback. `dart:io` `Platform` only inside native branch files.
4. The stub implements the whole interface, reports unsupported, and returns from every call the UI can reach without throwing.
5. Callers (UI, bootstrap) import only the selector, never a branch file.
6. Generated bindings (FFI, `flutter_rust_bridge`) keep their generated native and web faces; a native function exposed to the web also builds for `wasm32` or has a web stub.

## 4. Tests

- VM unit test for the stub: `isSupported` is false, each call returns the unsupported result, nothing throws.
- Unit test for the native branch where it can run on the machine; a `@TestOn('browser')` test for a web branch (`flutter test --platform chrome`).
- Widget test that the UI hides or explains the feature when `isSupported` is false.

## 5. Checks (before handoff and before approval)

1. **Static import graph** (every target, paused or not): list platform-only imports and confirm each one is in a branch file:

   ```bash
   grep -rnE "^import '(dart:(ffi|io|html|js_interop)|package:web/)" --include=*.dart <app>/lib <packages>/*/lib \
     | grep -vE "_(io|native|ffi|web|stub)\.dart:|/stubs/|_generated"
   ```

   Then check each plugin added to a `pubspec.yaml` against the matrix. Any hit reachable from the entrypoint without a selector is a blocker. A repository with its own import-graph script names it in SPECIFICS.
2. **Compile**: build the web for every diff that touches a platform-only import, a plugin dependency, the entrypoint or a bootstrap file; build each other target the project has not paused (the paused list and the exact build command are in SPECIFICS).
3. **Report** per target: `PASS`, `FAIL`, or `NOT RUN: <reason>`. A target that was not built is reported as not run, never as green.

## 6. Review

Blocks approval: a platform-only import reachable from the entrypoint without a selector; a stub without a test; a client-facing spec without the `Platforms` table; a plugin added without its platforms checked; a web build not run on a diff that required it, reported as green.
