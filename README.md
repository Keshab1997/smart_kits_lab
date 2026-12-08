# smart_kits_lab

Umbrella `smart_core` package + compatibility lab app + CI matrix for the
Keshab1997 Flutter kit ecosystem (~34 kits, 20+ apps).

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
  `in_app_review`, `pdf`, `qr`, `image`). 28 kits.
- **Tier-2 → app-level**: needs Android/iOS platform config —
  `admin_api_key_manager`, `smart_ad_kit`, `smart_app_updater_kit`,
  `smart_firebase_kit`, `smart_notify_kit`, `smart_ocr_ai_bridge`.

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
run per batch): matrix over `smart_core` + `lab_app` → `flutter pub get`,
`flutter analyze --fatal-infos`, `flutter test`.
