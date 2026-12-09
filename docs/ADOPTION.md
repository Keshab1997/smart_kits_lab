<!-- GENERATED FILE — do not edit by hand. Regenerate with:
     python3 tool/adoption_report.py -->

# ADOPTION — kit → `smart_core` migration status

Fetchable **20/20** · migrated **3** · smart_core-ready **0** · tier2-only **3**

Scanned from `tool/app_inventory.json` · classified against `tool/kit_pins.json` (31 Tier-1 + 6 Tier-2 pins) · step-by-step instructions in [MIGRATION.md](MIGRATION.md).

## Scoreboard

| app | branch | verdict | on smart_core | kit deps left | tier-1 | tier-2 | unknown | keep direct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `khoroch-diary` | `main` | **MIGRATED** | yes | 0 | 0 | 0 | 0 | 0 |
| `ai-teacher` | `main` | **MIGRATED** | yes | 2 | 0 | 2 | 0 | 1 |
| `karmopath` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `quizbaaz` | `main` | **TIER2_ONLY** | – | 2 | 0 | 2 | 0 | 0 |
| `SpeakEasy` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `GrammarBondhu` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `metro-dash` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `kolkata-taxi-rush` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `ink-fight` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `secret-calculator` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `docify` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `prescription-scanner` | `main` | **TIER2_ONLY** | – | 1 | 0 | 1 | 0 | 0 |
| `AI-Image-Scan` | `master` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `image-to-text-flutter` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `ReplyMate-AI` | `main` | **TIER2_ONLY** | – | 1 | 0 | 1 | 0 | 0 |
| `keepit` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `app-remover` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `spendstory` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `classbondhu-student-planner` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `flutter-app-starter` | `main` | **MIGRATED** | yes | 0 | 0 | 0 | 0 | 0 |

Verdicts: `MIGRATED` already depends on the `smart_core` umbrella (remaining kit deps shown in *kit deps left*) · `SMART_CORE_READY` ≥1 Tier-1 dep · `TIER2_ONLY` only Tier-2 / keep-direct Keshab1997 deps · `NO_KITS` pubspec has no kit dep · `NO_PUBSPEC` HTTP 404 at every declared path · `UNREACHABLE` network failure after one retry.

Apps that keep their Flutter package in a subdirectory declare it in `tool/app_inventory.json` (`pubspecs: [...]`), so monorepos are scanned at the right path instead of being reported as `NO_PUBSPEC`.

Dependency buckets: **migrates to smart_core** (Tier-1 pin) · **stays direct** (Tier-2 pin) · **hub client — keep direct** — `https://github.com/Keshab1997/ai_key_hub.git` (package `ai_key_hub_client`, a subdirectory package): infrastructure, never pinned and never re-exported by `smart_core`, so it always stays a direct dependency and is *not* a missing pin · **unknown — candidate pin** (any other Keshab1997 git dep not in `tool/kit_pins.json`).

`ai_key_hub` supersedes `admin_api_key_manager` for admin/API keys; the latter stays a Tier-2 pin for apps that still use it.

## Per-app detail

### `khoroch-diary` — **MIGRATED**

`https://raw.githubusercontent.com/Keshab1997/khoroch-diary/main/pubspec.yaml`

_Already on `smart_core` — 0 leftover Tier-1 kit deps._

Nothing to paste — the umbrella is already a dependency. Remaining kit deps above still resolve directly (Tier-2 keeps them for native setup; leftover Tier-1 entries can be deleted).

### `ai-teacher` — **MIGRATED**

`https://raw.githubusercontent.com/Keshab1997/ai-teacher/main/pubspec.yaml`

_Already on `smart_core` — 0 leftover Tier-1 kit deps._

| package | source | action | ref |
| --- | --- | --- | --- |
| `ai_key_hub_client` | `Keshab1997/ai_key_hub` (`client_dart`) | hub client — keep direct | `main` |
| `smart_app_updater_kit` | `Keshab1997/smart_app_updater_kit` | stays direct | `main` |
| `smart_notify_kit` | `Keshab1997/smart_notify_kit` | stays direct | `main` |

Nothing to paste — the umbrella is already a dependency. Remaining kit deps above still resolve directly (Tier-2 keeps them for native setup; leftover Tier-1 entries can be deleted).

### `karmopath` — **NO_KITS**

`https://raw.githubusercontent.com/Keshab1997/karmopath/main/pubspec.yaml`

_No Keshab1997 kit git dependency in `pubspec.yaml`._

### `quizbaaz` — **TIER2_ONLY**

`https://raw.githubusercontent.com/Keshab1997/quizbaaz/main/pubspec.yaml`

| package | source | action | ref |
| --- | --- | --- | --- |
| `admin_api_key_manager` | `Keshab1997/admin_api_key_manager` | stays direct | `master` |
| `smart_ocr_ai_bridge` | `Keshab1997/smart_ocr_ai_bridge` | stays direct | `main` |

```yaml
dependencies:
  smart_core:
    git:
      url: https://github.com/Keshab1997/smart_kits_lab.git
      path: smart_core
```

No individual kit dependency block to delete — the `smart_core` line above is additive.

### `SpeakEasy` — **NO_KITS**

`https://raw.githubusercontent.com/Keshab1997/SpeakEasy/main/pubspec.yaml`

_No Keshab1997 kit git dependency in `pubspec.yaml`._

### `GrammarBondhu` — **NO_KITS**

`https://raw.githubusercontent.com/Keshab1997/GrammarBondhu/main/pubspec.yaml`

_No Keshab1997 kit git dependency in `pubspec.yaml`._

### `metro-dash` — **NO_KITS**

`https://raw.githubusercontent.com/Keshab1997/metro-dash/main/pubspec.yaml`

_No Keshab1997 kit git dependency in `pubspec.yaml`._

### `kolkata-taxi-rush` — **NO_KITS**

`https://raw.githubusercontent.com/Keshab1997/kolkata-taxi-rush/main/pubspec.yaml`

_No Keshab1997 kit git dependency in `pubspec.yaml`._

### `ink-fight` — **NO_KITS**

`https://raw.githubusercontent.com/Keshab1997/ink-fight/main/pubspec.yaml`

_No Keshab1997 kit git dependency in `pubspec.yaml`._

### `secret-calculator` — **NO_KITS**

`https://raw.githubusercontent.com/Keshab1997/secret-calculator/main/pubspec.yaml`

_No Keshab1997 kit git dependency in `pubspec.yaml`._

### `docify` — **NO_KITS**

`https://raw.githubusercontent.com/Keshab1997/docify/main/pubspec.yaml`

_No Keshab1997 kit git dependency in `pubspec.yaml`._

### `prescription-scanner` — **TIER2_ONLY**

`https://raw.githubusercontent.com/Keshab1997/prescription-scanner/main/apps/mobile/pubspec.yaml`

`https://raw.githubusercontent.com/Keshab1997/prescription-scanner/main/apps/admin/pubspec.yaml`

| package | source | action | ref | pubspec |
| --- | --- | --- | --- | --- |
| `admin_api_key_manager` | `Keshab1997/admin_api_key_manager` | stays direct | `master` | `apps/mobile/pubspec.yaml` |

```yaml
dependencies:
  smart_core:
    git:
      url: https://github.com/Keshab1997/smart_kits_lab.git
      path: smart_core
```

No individual kit dependency block to delete — the `smart_core` line above is additive.

### `AI-Image-Scan` — **NO_KITS**

`https://raw.githubusercontent.com/Keshab1997/AI-Image-Scan/master/pubspec.yaml`

_No Keshab1997 kit git dependency in `pubspec.yaml`._

### `image-to-text-flutter` — **NO_KITS**

`https://raw.githubusercontent.com/Keshab1997/image-to-text-flutter/main/pubspec.yaml`

_No Keshab1997 kit git dependency in `pubspec.yaml`._

### `ReplyMate-AI` — **TIER2_ONLY**

`https://raw.githubusercontent.com/Keshab1997/ReplyMate-AI/main/pubspec.yaml`

| package | source | action | ref |
| --- | --- | --- | --- |
| `admin_api_key_manager` | `Keshab1997/admin_api_key_manager` | stays direct | `0d54a57fb553357b53126dd4085c71c4515b120e` |

```yaml
dependencies:
  smart_core:
    git:
      url: https://github.com/Keshab1997/smart_kits_lab.git
      path: smart_core
```

No individual kit dependency block to delete — the `smart_core` line above is additive.

### `keepit` — **NO_KITS**

`https://raw.githubusercontent.com/Keshab1997/keepit/main/flutter_app/pubspec.yaml`

_No Keshab1997 kit git dependency in `flutter_app/pubspec.yaml`._

### `app-remover` — **NO_KITS**

`https://raw.githubusercontent.com/Keshab1997/app-remover/main/pubspec.yaml`

_No Keshab1997 kit git dependency in `pubspec.yaml`._

### `spendstory` — **NO_KITS**

`https://raw.githubusercontent.com/Keshab1997/spendstory/main/pubspec.yaml`

_No Keshab1997 kit git dependency in `pubspec.yaml`._

### `classbondhu-student-planner` — **NO_KITS**

`https://raw.githubusercontent.com/Keshab1997/classbondhu-student-planner/main/pubspec.yaml`

_No Keshab1997 kit git dependency in `pubspec.yaml`._

### `flutter-app-starter` — **MIGRATED**

`https://raw.githubusercontent.com/Keshab1997/flutter-app-starter/main/pubspec.yaml`

_Already on `smart_core` — 0 leftover Tier-1 kit deps._

Nothing to paste — the umbrella is already a dependency. Remaining kit deps above still resolve directly (Tier-2 keeps them for native setup; leftover Tier-1 entries can be deleted).

---

Generated by `tool/adoption_report.py` — re-run it after any app bumps a kit. For each `SMART_CORE_READY` app: run `python3 tool/migrate_app.py --repo-dir <checkout>` (or paste the snippet over its kit git deps), delete the listed blocks, rewrite imports to `package:smart_core/smart_core.dart`, then `flutter pub get`.
