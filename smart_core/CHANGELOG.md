# Changelog

All notable changes to `smart_core` are documented here. This package follows
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## Unreleased

### Added

- **`smart_analytics_kit` and `smart_referral_kit` joined the umbrella**
  (kit count 29 → 31): full re-exports, no `hide` clauses — `flutter analyze`
  confirms zero symbol collisions across all 31 Tier-1 libraries.

## 0.1.0 — 2026-12-08

First release. Umbrella package for the Smart Kits fleet.

### Added

- Single entrypoint `package:smart_core/smart_core.dart` re-exporting all
  **29 Tier-1 kits**:
  `app_pulse_kit`, `bangla_kit`, `local_vault_backup`, `smart_admin_kit`,
  `smart_ai_chat_kit`, `smart_app_lock_kit`, `smart_charts_stats_kit`,
  `smart_cloud_sync_kit`, `smart_crash_diagnostics_kit`,
  `smart_csv_whatsapp_kit`, `smart_design_kit`, `smart_form_inputs_kit`,
  `smart_game_hud_kit`,
  `smart_help_faq_kit`, `smart_image_prep_kit`, `smart_legal_consent_kit`,
  `smart_onboarding_kit`, `smart_paywall_pro_kit`, `smart_permission_kit`,
  `smart_pdf_export_kit`, `smart_quiz_flashcard_kit`, `smart_review_feedback`,
  `smart_search_filter_kit`, `smart_share_card`, `smart_state_views_kit`,
  `smart_streaks_gamify_kit`, `smart_supabase_kit`, `smart_upi_qr_kit`,
  `smart_voice_speech_kit`.
- All kits declared as **git dependencies** (no `ref` pin) so the umbrella
  tracks the fleet's `main`.
- **`smart_design_kit` joined the umbrella** (kit count 28 → 29): full
  re-export, no `hide` clauses — `SmartTheme`, `SmartPreset`, `SmartPalette`,
  `SmartShape`, `SmartType`, `SmartBadge`, `SmartHeroHeader`,
  `SmartSectionTitle` and `SmartStatTile` were verified collision-free against
  the other 28 kits. Apps now get the whole Material 3 design system from the
  single `smart_core` import (`SmartTheme.light(preset: SmartPreset.leaf)`).
- Smoke test grew from 6 to **9 tests**: `SmartTheme.light()`/`.dark()` build for
  every `SmartPreset` (azure, leaf, noir, pop), `SmartPalette.of(preset,
  brightness).primary` resolves for both brightnesses, and the design widgets
  render from the umbrella import.
- `shared_preferences ^2.3.2` as a direct dependency, used by the
  SharedPreferences-backed smoke test.
- `test/smart_core_smoke_test.dart` — imports only the umbrella barrel and
  exercises six kits working together (bangla formatting, form validation,
  chart/currency formatting, search ranking + async state views, persistent
  streak, and widget rendering).
- `analysis_options.yaml` based on `flutter_lints ^5.0.0`.

### Notes

- `publish_to: none` — distributed by git/path only.
- **Zero exports hidden**: no symbol collisions were found across the 29
  Tier-1 libraries.
- **Tier-2 kits intentionally excluded** (`admin_api_key_manager`,
  `smart_ad_kit`, `smart_app_updater_kit`, `smart_firebase_kit`,
  `smart_notify_kit`, `smart_ocr_ai_bridge`) — depend on them directly.
