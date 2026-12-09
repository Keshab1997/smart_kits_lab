# smart_kits_lab

Umbrella `smart_core` package + compatibility lab app + CI matrix for the
Keshab1997 Flutter kit ecosystem (**37 kits** — 31 Tier-1 + 6 Tier-2 — used
across 20+ apps).

## Why

Every app wires 5–15 git-dependency kits by hand. Version drift, export
collisions and pub-solver conflicts only surface inside a real app build.
This repo makes the whole kit set resolve, analyze and test **together**,
once, in CI — before any app sees it.

## Structure

| Path | What |
|---|---|
| `smart_core/` | Umbrella package: one dependency, one import for every Tier-1 kit |
| `lab_app/` | Demo app wiring every Tier-1 kit; smoke tests prove they coexist |
| `tool/` | `preflight.py` (runs on every push), `gen_catalog.py`, `compat_check.py`, `kit_pins.json` |
| `VERSION_CATALOG.md` | Generated tier/version table (source of truth: `tool/kit_pins.json`) |
| `docs/MIGRATION.md` | How an existing app switches to `smart_core` |

## Tiers

- **Tier-1 → `smart_core`**: pure Dart or light shared plugins
  (`shared_preferences`, `url_launcher`, `http`, `crypto`, `package_info_plus`,
  `in_app_review`, `pdf`, `qr`, `image`). **31 kits** — every one re-exported
  by `smart_core` behind the single `package:smart_core/smart_core.dart`
  import (see the `in_smart_core` column in
  [VERSION_CATALOG.md](VERSION_CATALOG.md)).
- **Tier-2 → app-level**: needs Android/iOS platform config — **6 kits**:
  `admin_api_key_manager`, `smart_ad_kit`, `smart_app_updater_kit`,
  `smart_firebase_kit`, `smart_notify_kit`, `smart_ocr_ai_bridge`.

Full per-kit table: [VERSION_CATALOG.md](VERSION_CATALOG.md) (versions,
`deps_class`, umbrella coverage). Exports: [docs/KIT_INDEX.md](docs/KIT_INDEX.md)
(37 kits, 478 symbols). Hygiene backlog: [docs/KIT_HEALTH.md](docs/KIT_HEALTH.md).
Hardcoded-colour audit: [docs/COLOR_AUDIT.md](docs/COLOR_AUDIT.md).

## Registry notes

- **`admin_api_key_manager` is legacy.** It is superseded by
  [`ai_key_hub`](https://github.com/Keshab1997/ai_key_hub) (private repo) —
  the central Supabase AI-key proxy with Dart clients `client_dart`
  (package `ai_key_hub_client`), `client_flutter_chat` and
  `client_flutter_ocr`. **New apps wire `ai_key_hub`, never
  `admin_api_key_manager`.** ai_key_hub is infrastructure, not a kit: it
  does not fit the pins schema (subdirectory package, `path:` git dep) and
  stays a direct dependency, like `flutter-builder`-style tooling.

## Adopt in an app

```yaml
dependencies:
  smart_core:
    git:
      url: https://github.com/Keshab1997/smart_kits_lab.git
      path: smart_core
```

```dart
import 'package:smart_core/smart_core.dart';
```

Then delete the individual kit git-deps this umbrella already covers
(see `docs/MIGRATION.md`).

## CI

`Flutter CI` workflow (`workflow_dispatch` only — the Captain dispatches one
run per batch), two jobs:

* **`compat gates (no Flutter)`** — `tool/compat_check.py`, `tool/preflight.py`
  and the `tool/tests` stdlib unittest suite, so pin/catalog/inventory drift
  fails in under a minute without a Flutter SDK.
* **`smart_core` + `lab_app`** (matrix) — `flutter pub get`,
  `flutter analyze --fatal-infos`, `flutter test`.
