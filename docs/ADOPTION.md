<!-- GENERATED FILE — do not edit by hand. Regenerate with:
     python3 tool/adoption_report.py -->

# ADOPTION — kit → `smart_core` migration status

Fetchable **18/20** · migrated **2** · smart_core-ready **1** · tier2-only **2**

Scanned from `tool/app_inventory.json` · classified against `tool/kit_pins.json` (29 Tier-1 + 6 Tier-2 pins) · step-by-step instructions in [MIGRATION.md](MIGRATION.md).

## Scoreboard

| app | branch | verdict | on smart_core | kit deps left | tier-1 | tier-2 | unknown | keep direct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `khoroch-diary` | `main` | **MIGRATED** | yes | 0 | 0 | 0 | 0 | 0 |
| `ai-teacher` | `main` | **SMART_CORE_READY** | – | 24 | 22 | 2 | 0 | 1 |
| `karmopath` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `quizbaaz` | `main` | **TIER2_ONLY** | – | 2 | 0 | 2 | 0 | 0 |
| `SpeakEasy` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `GrammarBondhu` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `metro-dash` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `kolkata-taxi-rush` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `ink-fight` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `secret-calculator` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `docify` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `prescription-scanner` | `main` | **NO_PUBSPEC** | – | 0 | 0 | 0 | 0 | 0 |
| `AI-Image-Scan` | `master` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `image-to-text-flutter` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `ReplyMate-AI` | `main` | **TIER2_ONLY** | – | 1 | 0 | 1 | 0 | 0 |
| `keepit` | `main` | **NO_PUBSPEC** | – | 0 | 0 | 0 | 0 | 0 |
| `app-remover` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `spendstory` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `classbondhu-student-planner` | `main` | **NO_KITS** | – | 0 | 0 | 0 | 0 | 0 |
| `flutter-app-starter` | `main` | **MIGRATED** | yes | 0 | 0 | 0 | 0 | 0 |

Verdicts: `MIGRATED` already depends on the `smart_core` umbrella (remaining kit deps shown in *kit deps left*) · `SMART_CORE_READY` ≥1 Tier-1 dep · `TIER2_ONLY` only Tier-2 / keep-direct Keshab1997 deps · `NO_KITS` pubspec has no kit dep · `NO_PUBSPEC` HTTP 404 · `UNREACHABLE` network failure after one retry.

Dependency buckets: **migrates to smart_core** (Tier-1 pin) · **stays direct** (Tier-2 pin) · **hub client — keep direct** — `https://github.com/Keshab1997/ai_key_hub.git` (package `ai_key_hub_client`, a subdirectory package): infrastructure, never pinned and never re-exported by `smart_core`, so it always stays a direct dependency and is *not* a missing pin · **unknown — candidate pin** (any other Keshab1997 git dep not in `tool/kit_pins.json`).

`ai_key_hub` supersedes `admin_api_key_manager` for admin/API keys; the latter stays a Tier-2 pin for apps that still use it.

## Per-app detail

### `khoroch-diary` — **MIGRATED**

`https://raw.githubusercontent.com/Keshab1997/khoroch-diary/main/pubspec.yaml`

_Already on `smart_core` — 0 leftover Tier-1 kit deps._

Nothing to paste — the umbrella is already a dependency. Remaining kit deps above still resolve directly (Tier-2 keeps them for native setup; leftover Tier-1 entries can be deleted).

### `ai-teacher` — **SMART_CORE_READY**

`https://raw.githubusercontent.com/Keshab1997/ai-teacher/main/pubspec.yaml`

| package | source | action | ref |
| --- | --- | --- | --- |
| `ai_key_hub_client` | `Keshab1997/ai_key_hub` (`client_dart`) | hub client — keep direct | `main` |
| `app_pulse_kit` | `Keshab1997/app_pulse_kit` | migrates to smart_core | `main` |
| `bangla_kit` | `Keshab1997/bangla_kit` | migrates to smart_core | `main` |
| `local_vault_backup` | `Keshab1997/local_vault_backup` | migrates to smart_core | `main` |
| `smart_ai_chat_kit` | `Keshab1997/smart_ai_chat_kit` | migrates to smart_core | `main` |
| `smart_app_updater_kit` | `Keshab1997/smart_app_updater_kit` | stays direct | `main` |
| `smart_charts_stats_kit` | `Keshab1997/smart_charts_stats_kit` | migrates to smart_core | `main` |
| `smart_cloud_sync_kit` | `Keshab1997/smart_cloud_sync_kit` | migrates to smart_core | `main` |
| `smart_crash_diagnostics_kit` | `Keshab1997/smart_crash_diagnostics_kit` | migrates to smart_core | `main` |
| `smart_help_faq_kit` | `Keshab1997/smart_help_faq_kit` | migrates to smart_core | `main` |
| `smart_image_prep_kit` | `Keshab1997/smart_image_prep_kit` | migrates to smart_core | `main` |
| `smart_legal_consent_kit` | `Keshab1997/smart_legal_consent_kit` | migrates to smart_core | `main` |
| `smart_notify_kit` | `Keshab1997/smart_notify_kit` | stays direct | `main` |
| `smart_onboarding_kit` | `Keshab1997/smart_onboarding_kit` | migrates to smart_core | `main` |
| `smart_paywall_pro_kit` | `Keshab1997/smart_paywall_pro_kit` | migrates to smart_core | `main` |
| `smart_pdf_export_kit` | `Keshab1997/smart_pdf_export_kit` | migrates to smart_core | `main` |
| `smart_permission_kit` | `Keshab1997/smart_permission_kit` | migrates to smart_core | `main` |
| `smart_quiz_flashcard_kit` | `Keshab1997/smart_quiz_flashcard_kit` | migrates to smart_core | `main` |
| `smart_review_feedback` | `Keshab1997/smart_review_feedback` | migrates to smart_core | `main` |
| `smart_search_filter_kit` | `Keshab1997/smart_search_filter_kit` | migrates to smart_core | `main` |
| `smart_share_card` | `Keshab1997/smart_share_card` | migrates to smart_core | `main` |
| `smart_state_views_kit` | `Keshab1997/smart_state_views_kit` | migrates to smart_core | `main` |
| `smart_streaks_gamify_kit` | `Keshab1997/smart_streaks_gamify_kit` | migrates to smart_core | `main` |
| `smart_supabase_kit` | `Keshab1997/smart_supabase_kit` | migrates to smart_core | `main` |
| `smart_voice_speech_kit` | `Keshab1997/smart_voice_speech_kit` | migrates to smart_core | `main` |

```yaml
dependencies:
  smart_core:
    git:
      url: https://github.com/Keshab1997/smart_core.git
      ref: main
```

Delete these 22 Tier-1 blocks (now covered by `smart_core`):

```yaml
  app_pulse_kit:  # Keshab1997/app_pulse_kit
  bangla_kit:  # Keshab1997/bangla_kit
  local_vault_backup:  # Keshab1997/local_vault_backup
  smart_ai_chat_kit:  # Keshab1997/smart_ai_chat_kit
  smart_charts_stats_kit:  # Keshab1997/smart_charts_stats_kit
  smart_cloud_sync_kit:  # Keshab1997/smart_cloud_sync_kit
  smart_crash_diagnostics_kit:  # Keshab1997/smart_crash_diagnostics_kit
  smart_help_faq_kit:  # Keshab1997/smart_help_faq_kit
  smart_image_prep_kit:  # Keshab1997/smart_image_prep_kit
  smart_legal_consent_kit:  # Keshab1997/smart_legal_consent_kit
  smart_onboarding_kit:  # Keshab1997/smart_onboarding_kit
  smart_paywall_pro_kit:  # Keshab1997/smart_paywall_pro_kit
  smart_pdf_export_kit:  # Keshab1997/smart_pdf_export_kit
  smart_permission_kit:  # Keshab1997/smart_permission_kit
  smart_quiz_flashcard_kit:  # Keshab1997/smart_quiz_flashcard_kit
  smart_review_feedback:  # Keshab1997/smart_review_feedback
  smart_search_filter_kit:  # Keshab1997/smart_search_filter_kit
  smart_share_card:  # Keshab1997/smart_share_card
  smart_state_views_kit:  # Keshab1997/smart_state_views_kit
  smart_streaks_gamify_kit:  # Keshab1997/smart_streaks_gamify_kit
  smart_supabase_kit:  # Keshab1997/smart_supabase_kit
  smart_voice_speech_kit:  # Keshab1997/smart_voice_speech_kit
```

Keep 1 hub-client dep as-is — infrastructure, not a kit; `smart_core` never re-exports it:

```yaml
  ai_key_hub_client:  # Keshab1997/ai_key_hub (path: client_dart) — hub client — keep direct
```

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
      url: https://github.com/Keshab1997/smart_core.git
      ref: main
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

### `prescription-scanner` — **NO_PUBSPEC**

`https://raw.githubusercontent.com/Keshab1997/prescription-scanner/main/pubspec.yaml`

_pubspec.yaml not at the repo root (HTTP 404)._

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
      url: https://github.com/Keshab1997/smart_core.git
      ref: main
```

No individual kit dependency block to delete — the `smart_core` line above is additive.

### `keepit` — **NO_PUBSPEC**

`https://raw.githubusercontent.com/Keshab1997/keepit/main/pubspec.yaml`

_pubspec.yaml not at the repo root (HTTP 404)._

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
